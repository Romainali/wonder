"""Measure usable QA pixels on common geographic grids for two historical survey queries."""
import argparse
import json
import time
from urllib.error import HTTPError, URLError
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen

import numpy as np
import rasterio
from pyproj import Geod, Transformer
from rasterio.windows import Window
from scipy.ndimage import distance_transform_edt

CATALOG = "https://planetarycomputer.microsoft.com/api/stac/v1/search?"
TOKEN = "https://planetarycomputer.microsoft.com/api/sas/v1/token/landsateuwest/landsat-c2"
_access = {}
WINDOWS = [("2017-02-18", "2017-04-05"), ("2023-08-25", "2024-01-10"),
           ("2024-09-01", "2024-12-31")]
ORIGIN = (-176.617361, 0.807176)
GEOD = Geod(ellps="WGS84")

def request(url):
    for attempt in range(5):
        try:
            return urlopen(url, timeout=90)
        except HTTPError as exc:
            if attempt == 4 or exc.code not in (429, 500, 502, 503, 504):
                raise
            delay = exc.headers.get("Retry-After", "")
            time.sleep(max(30 * (attempt+1), int(delay) if delay.isdigit() else 0))
        except (TimeoutError, URLError):
            if attempt == 4:
                raise
            time.sleep(15 * (attempt+1))

def catalog(start, end):
    params = dict(collections="landsat-c2-l2", bbox="-177.4099,1.7806,-177.1635,2.0639",
                  datetime=start+"T00:00:00Z/"+end+"T23:59:59Z", limit=100)
    with request(CATALOG + urlencode(params)) as stream:
        page = json.load(stream)
    if any(link["rel"] == "next" for link in page["links"]):
        raise ValueError("Split interval before processing paginated results")
    return sorted([f for f in page["features"] if f["id"].startswith(("LC08_", "LC09_"))
                   and "_074059_" in f["id"] and f["id"].endswith(("_T1", "_T2"))],
                  key=lambda f: f["properties"]["datetime"])

def asset_url(url):
    if not url.startswith("https://landsateuwest.blob.core.windows.net/landsat-c2/"):
        raise ValueError("Unexpected asset provider")
    if time.monotonic() >= _access.get("refresh", 0):
        with request(TOKEN) as response:
            _access["token"] = json.load(response)["token"]
        _access["refresh"] = time.monotonic() + 900
    return url + "?" + _access["token"]

def fetch(feature, cache):
    path = cache / (feature["id"] + ".tif")
    if path.exists():
        return path
    url = feature["assets"]["qa_pixel"]["href"]
    time.sleep(10)
    signed = asset_url(url)
    with request(signed) as response:
        data = response.read(32_000_001)
    if len(data) > 32_000_000 or data[:2] not in (b"II", b"MM"):
        raise ValueError("Unexpected QA raster")
    partial = path.with_suffix(".part")
    partial.write_bytes(data)
    partial.replace(path)
    return path

def grid(center, samples):
    a = 10 * ((np.arange(samples) + 0.5) / samples - 0.5)
    s, b = np.meshgrid(center+a, -11+a, indexing="ij")
    angle = 337 + np.degrees(np.arctan2(b, s))
    lon, lat, _ = GEOD.fwd(np.full(s.shape, ORIGIN[0]), np.full(s.shape, ORIGIN[1]),
                           angle, 1852*np.hypot(s,b))
    return lon, lat

def mask_grid(ds, grid_points):
    lon, lat = grid_points
    x,y = Transformer.from_crs(4326, ds.crs, always_xy=True).transform(lon,lat)
    col, row = (~ds.transform) * (x,y)
    col, row = np.floor(col).astype(int), np.floor(row).astype(int)
    pad = 12
    xmin, ymin = col.min()-pad, row.min()-pad
    width, height = col.max()-xmin+pad+1, row.max()-ymin+pad+1
    raster = ds.read(1, window=Window(xmin,ymin,width,height),boundless=True,fill_value=1)
    # QA bits 0..5: fill, dilated cloud, cirrus, cloud, shadow, snow.
    good = (raster & 63) == 0
    distance = distance_transform_edt(good) if not good.all() else np.full(good.shape,np.inf)
    i,j = row-ymin,col-xmin
    return [good[i,j], (distance[i,j] > 3), (distance[i,j] > 10)]

def run(start, end, cache, samples):
    features = catalog(start,end)
    grids = {c:grid(c,samples) for c in (75,79)}
    counts = {c:np.zeros((3,samples,samples),dtype=np.uint16) for c in grids}
    rows = []
    for f in features:
        path = fetch(f,cache)
        with rasterio.open(path) as ds:
            if tuple(round(v) for v in ds.res) != (30,30):
                raise ValueError("Expected a native 30 m grid")
            item = dict(id=f["id"],utc=f["properties"]["datetime"],scene_cloud=f["properties"]["eo:cloud_cover"])
            for c in grids:
                masks = np.array(mask_grid(ds,grids[c]))
                counts[c] += masks
                item[str(c)] = masks.mean(axis=(1,2)).round(6).tolist()
            rows.append(item)
    return dict(interval=[start,end],samples_per_side=samples,scenes=rows,
                ever_clear={str(c):(v>0).mean(axis=(1,2)).round(6).tolist() for c,v in counts.items()})

if __name__ == "__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--dates",nargs=2,metavar=("START","END"))
    p.add_argument("--cache",type=Path,default=Path("qa-cache"))
    p.add_argument("--samples",type=int,default=600)
    args=p.parse_args()
    args.cache.mkdir(parents=True,exist_ok=True)
    for start,end in ([args.dates] if args.dates else WINDOWS):
        print(json.dumps(run(start,end,args.cache,args.samples)),flush=True)

# Public identifications in the Nepal royal massacre

## A named intermediary on June 6

On June 6, 2001, the Associated Press published Suraj Shamsher Rana's account attributing the killings to Crown Prince Dipendra. Rana, the queen's brother, told the agency he had spoken with survivors. He was absent from the gathering. The Independent subsequently credited AP for his account. The two publications establish one named intermediary. The survivors behind his account are unidentified in these passages, so overlap with later named witnesses remains possible. [AP in Deseret News](https://www.deseret.com/2001/6/6/19590058/crown-prince-was-killer-kin-of-nepal-queen-says/) · [The Independent](https://www.independent.co.uk/news/world/asia/queen-s-brother-tells-how-crown-prince-ran-amok-9222887.html)

Run `python3 relay.py` from this directory with Python 3 and curl. The script checks public page text for the publication date, agency, speaker, absence, survivor sourcing and republication credit. Read the linked reports to assess the interpretation. Website redesigns or access restrictions can interrupt a rerun.

## Star News, June 6

Rahul Bedi's June 7 report quotes Neer Shah explaining his belief that Dipendra was responsible in terms of information he had gathered. It dates his Star News interview to the preceding day. A separate June 7 newspaper report also identifies the Star TV interview. These two articles trace back to one broadcast. The quoted words supply no firsthand observation of the shooting. The original broadcast, with its questions and surrounding remarks, remains to be located. Run `python3 attribution.py star`. [The Irish Times](https://www.irishtimes.com/news/name-killer-say-nepal-royal-family-survivors-1.311814) · [Los Angeles Times](https://www.latimes.com/archives/la-xpm-2001-jun-07-mn-7514-story.html)

## Independent checks

Run `python3 attribution.py june7` to check the dated BBC and CNN attributions by Maheswar Kumar Singh and Rajiv Shahi and the June 14 report of the inquiry finding. Singh describes hearing later events. Shahi says he heard others report the king's initial injury. Read the speaker labels in context. The BBC archive uses legacy HTTP. [BBC](http://news.bbc.co.uk/1/hi/world/south_asia/1375616.stm) · [CNN](https://transcripts.cnn.com/show/lt/date/2001-06-07/segment/15) · [The Guardian](https://www.theguardian.com/world/2001/jun/14/nepal)

Run `python3 attribution.py phone` to compare the 2024 introduction and translated interview with the English committee summary and formation statement. The interview calls the matter personal. The summary describes a close relationship. The introduction identifies the House Speaker as chair, while the formation statement names the chief justice. The test covers these text-level differences. Authenticating the audio requires the recording. [Nepali Times](https://nepalitimes.com/1-june-2001-fvoqirmw) · [Committee text on RAOnline](https://www.raonline.ch/pages/story/np/npstory22h.html)

## Two Nepali print sources and their stated origins

*Mulyankan*, Asar 2058, issue 88, pp. 12–14, runs Shyam Shrestha's reconstruction. The credit at the lower right of p. 14 explicitly traces it to eyewitness statements included in the high-level committee report. Count it as a contemporary reader of those statements. Rama Parajuli's journal article prints a Nepali text of the findings on pp. 199–207. Footnote 2 identifies it as the text submitted to the king. Its last page ends at finding 23. Readers looking for an individual speaker's original deposition need a different record. [Mulyankan, p. 14](https://archivenepal.s3.amazonaws.com/digitalhimalaya/collections/journals/mulyankan/pdf/Mulyankan_18_88.pdf#page=14) · [Parajuli, p. 199](https://www.martinchautari.org.np/storage/files/sinhas-vol7-no1-rama-parajuli.pdf#page=25)

Run `python3 editions.py` to check the file hashes and obtain the page links. Inspect the print credits and headings visually. The hashes establish which files we examined. The sourcing conclusions come from reading the pages.


## What the committee said about the phone testimony

The Nepali-language reprint puts both propositions on the same printed page. In finding 5 the committee says the recorded testimony confirmed closeness. It also names aides and a friend as sources concerning the relationship and says the parents confirmed contact. In finding 6 the committee says Devyani treated the subject as personal and declined to elaborate. These are different speakers' propositions in the findings. Their juxtaposition was present in the Nepali publication before the later English interview article. The distinction matters when judging claims about motive. [Parajuli, p. 201, points 5–6](https://www.martinchautari.org.np/storage/files/sinhas-vol7-no1-rama-parajuli.pdf#page=27)

Run `python3 editions.py` and open the link marked printed p. 201. In the final two lines of point 5 locate घनिष्टता रहेको तथ्य पुष्टि. At the beginning of point 6 locate आफ्नो व्यक्तिगत विषय. Compare `python3 attribution.py phone` for the English texts.

## Finding the June 6 broadcast

A public filing hosted by India's securities regulator identifies NDTV as a producer of STAR News programming under an agreement dated February 21, 1997 that ended March 31, 2003. June 6, 2001 falls within that interval. The production archive and the broadcaster's transmission logs are two places to look for the Neer Shah interview, including under the spelling Nir Shah. Present custody and survival of that particular recording remain unknown. Run `python3 editions.py` for the verified page. [Filing, PDF p. 23](https://www.sebi.gov.in/takeover/ndtvlof.pdf#page=23)

AP Archive separately catalogs footage of Rajiv Shahi's June 7 press conference as *Eyewitness account of killings + file*. Its title and credited publisher are verifiable via YouTube's public oEmbed metadata. [AP Archive catalog entry](https://www.youtube.com/watch?v=2BuI34SQZak)

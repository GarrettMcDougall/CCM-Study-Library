# Weekly ingest rules (read by the Friday scheduled task)

Goal: find study material sent to garrett.mcdougall@medportal.ca in the past 8 days for the McMaster
Critical Care Medicine (CCM) fellowship, put each file in the right Google Drive topic folder, and list it in library.json.

## What counts
- CCM academic half day (AHD / "academic half day" / "half day") slides, handouts, readings, recordings.
- CCM journal club agendas and articles; CCM simulation/skills-day materials; guidelines, calculators and
  study links shared among the CCM fellows.
- Typical senders: ccmadmin@mcmaster.ca, vicentit@mcmaster.ca, centofj@mcmaster.ca, oczkowsj@mcmaster.ca,
  CCM chiefs and co-fellows (briony.lago, ghazal.haddad, sara.al-rasbi, suraj.gopinathbirla, abdullah.almakimi,
  achieng.tago, suhail.almansoori, gindi.monica@gmail.com / monica.gindi), and CCM faculty forwarding slides.
  Subjects are not consistent — judge by content.

## What to skip (add the message ID to processed.json anyway)
- Emergency Medicine program mail (pgemerg@mcmaster.ca, EM AHD, EM journal club, EM schedules), CAEP newsletters.
- Calendar holds / Zoom-link-only emails with no material, evaluation-form emails, scheduling, CCCA shift
  coverage (cccaprogram@hhsc.ca), parking, admin, social events, anything personal or about patients.
- Images in signatures (image00x.png, pastedImage.png), .ics invites, smime.p7s.
- Any file that appears to contain patient-identifying information: do NOT upload; flag it in the summary.

## Where things go
Folder IDs are in tools/folders.json. Domains (use exactly these names):
Resuscitation & Shock · Airway & Mechanical Ventilation · Cardiovascular & Hemodynamics · Neurocritical Care ·
Renal, Fluids & CRRT · Infectious Disease & Sepsis · GI, Liver & Nutrition · Hematology & Transfusion ·
Trauma & Surgical Critical Care · Toxicology, Endocrine & Metabolic · Pharmacology, Sedation & Analgesia ·
Ethics, Communication & End-of-Life · Research Methods & Evidence · Journal Club · Quality, Safety & Leadership ·
Program & Curriculum

- Journal club: agenda → Journal Club; each article → its clinical domain (type "Journal article",
  presenter "Presenter: Dr. X", session "CCM Journal Club").
- File names: "<Short descriptive title> (<Presenter or source>).<ext>", e.g.
  "CRRT – AHD slides (Dr. Julian Owen).pdf". Trial acronyms first for articles.
- Upload with disableConversionToGoogleType=true. The root folder is shared "anyone with link", files inherit it.
- Google Drive links in emails: copy the file into the topic folder with copy_file (keeps the library self-contained).
  If the copy fails, list it as a Link item using the original URL.
- Other links (Dropbox, journal pages, websites, recordings): list as format "Link" without uploading.
- Attachments over the 12 MB download limit: add a library item with "pending": true and url "" and tell Garrett
  in the summary so he can drag it into the folder.
- Duplicates: before uploading, search the target folder for the same title; skip if present.

## To Be Sorted folder (uploads from fellows)
Folder ID: tools/folders.json → "To Be Sorted". Anyone with the link can upload here.
Each run, list its files (search_files with parentId). For each file not already in processed.json "driveFiles":
- Open/read enough to identify topic, presenter and date (file name, first pages). Skip and flag anything with patient information.
- copy_file it into the right topic folder with a clean name (naming rule above), then add it to library.json.
- Try trash_file on the original; if Drive refuses (files uploaded by others often can't be changed), leave it.
- Add the original file ID to processed.json "driveFiles" either way, so it is never added twice.

## Item fields (library.json)
title, date (session or email date), domain, type (Lecture slides · Handout · Reading · Journal article ·
Journal club agenda · Tool / calculator · Recording · Guideline · Summary · Simulator · Website · Program document),
presenter (the speaker or article presenter only — never "Shared by …"; leave empty if none), session (e.g. "AHD: CRRT"), format, url, id. Use tools/add_items.py to append.

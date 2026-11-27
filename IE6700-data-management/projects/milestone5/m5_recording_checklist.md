# HomeRelay Milestone 5: Recording Checklist

Due with the final, Fri Dec 18 (final week, no extensions). Check the exact due time on Canvas. Max 15 minutes, MP4 or MOV. Aim for about 14:30 so a slow moment doesn't push you over.

Files you need (all in `C:\Users\alexa\DAE\DADS6700 Data Management\Milestone5\` unless noted):
- `Houston_Milestone5_HomeRelay.pptx`, the slides (speaker notes have the Part I script)
- `m5_mysql_demo.sql`, the 9 demo queries
- `m5_mysql_demo_outputs.txt`, what each query should return, so you know it worked
- `m5_mongodb_demo.js`, the MongoDB demo queries (Part III), with the Compass Filter/Project/Sort text in the comments
- `m5_mongodb_demo_outputs.txt`, what each MongoDB query should return
- `m5_speaker_script.md`, the full script with clock marks
- The app notebook: `C:\Users\alexa\DAE\DADS6700 Data Management\Milestone3\Houston_Milestone3_HomeRelay_App.ipynb`

---

## 1. The day before (about 20 minutes)

- [ ] Read the script out loud once with a timer. If Part I runs past 5:15, cut a sentence or two from slides 6 to 9, not from the relational slides' key points.
- [ ] Put the script somewhere you can read it without it showing up in the recording, like your phone or the tablet propped next to the screen. Don't keep it in a window on the screen you're recording.
- [ ] Do one dry run of Part III in Compass (section 3 below) so the Filter, Options, and shell clicks are in your hands.

## 2. Start the services

- [ ] **MySQL.** The service is set to Manual, so it might be stopped after a reboot. Open PowerShell **as administrator** (right-click Start, Terminal (Admin)) and run:
  ```powershell
  Start-Service MySQL84
  Get-Service MySQL84
  ```
  Status should say `Running`.
- [ ] **MongoDB.** The service is set to Automatic, so it should already be up after a reboot. Check it (a normal PowerShell window is fine for this one):
  ```powershell
  Get-Service MongoDB
  ```
  Status should say `Running`. If it says `Stopped`, open PowerShell as administrator and run `Start-Service MongoDB`.

## 3. Open everything, in this order

Opening them in this order makes Alt+Tab go roughly slide show, then Workbench, then Compass, then Jupyter.

- [ ] **Jupyter.** Start Jupyter the way you normally do (Anaconda), open `Houston_Milestone3_HomeRelay_App.ipynb` from the Milestone3 folder.
  - Restart the kernel and clear outputs: **Kernel > Restart Kernel and Clear Outputs of All Cells** (JupyterLab) or **Kernel > Restart & Clear Output** (classic Notebook). You'll run the cells live during Part IV.
  - Zoom the browser to about 125% (Ctrl and +) so code and charts are readable on video.
- [ ] **MongoDB Compass.** Open Compass (Start menu, MongoDB Compass) and connect the saved connection **HomeRelay Local** (mongodb://localhost:27017). If it isn't in the list, click Add new connection, paste that string, Save & Connect.
  - Click **homerelay** in the left sidebar and check the counts: dispatch_attempts 89, invoices 53, landlords 20, properties 22, tickets 60, vendors 20.
  - Open `m5_mongodb_demo.js` in **Notepad** (right-click, Open with, Notepad) and keep it where you can copy from it. The Filter, Project, and Sort text for Q1 and Q2 is in the comment lines above each query, Q3 is pasted whole.
  - Dry run: properties, Documents tab, paste the Q1 Filter, click **Options** to show the Project box, paste the Project, Find, expect 2 documents. Then tickets, paste the Q2 Filter, Project, and Sort, Find, expect 4 documents, and check that **Table view** (the grid icon above the results) shows them on one screen.
  - Dry run the shell: hover over HomeRelay Local in the sidebar, click the **>_** icon (Open MongoDB shell), type `use homerelay`, Enter, paste Q3, Enter, expect 4 results (Emergency 6.5 hours, High 23.7, Medium 62.1, Low 145.4).
  - Zoom Compass to about 125% (Ctrl and +) so the documents read on video. Then clear the filters (Reset), close the shell tab, and leave Compass on the homerelay collections list, which is where Part III starts.
- [ ] **MySQL Workbench.** Open the saved connection **"HomeRelay Local"**. File > Open SQL Script > `m5_mysql_demo.sql`, so all 9 queries sit in one tab.
  - Run the `USE homerelay;` line once before recording (click it, Ctrl+Enter), so the queries don't need the schema picked.
  - Make the editor font bigger if it looks small. You want the query text readable on a 1080p video.
  - Drag the splitter so the results panel gets about half the window. Q3 and Q8 are the widest results.
  - Do one dry run of all 9 now. Row counts to expect: Q1 7, Q2 5, Q3 10, Q4 3, Q5 10, Q6 3, Q7 4, Q8 12, Q9 10.
  - Ctrl+Enter runs only the statement the cursor is in. If your Workbench version uses a different shortcut, use the lightning bolt with the cursor icon ("execute the statement under the cursor"), not the plain lightning bolt, which runs the whole file.
- [ ] **PowerPoint.** Open the deck and start the slide show from slide 1 (F5) right before you hit record.

## 4. Clean up the screen

- [ ] Turn on Do not disturb (Windows notifications), quit KakaoTalk, Slack, Outlook, anything that can pop up.
- [ ] Close browser tabs you don't want on camera, and hide desktop icons if they're messy (right-click desktop, View, uncheck Show desktop icons).
- [ ] Screen resolution 1920x1080 is ideal. Leave display scaling where it is unless text looks tiny.

## 5. Pick a recorder

Use one of these. Both give an MP4 directly.

**Option A: Zoom local recording** (what the course article describes, follow it if anything below differs)
1. Start a Zoom meeting with just yourself.
2. Share Screen, pick your **whole screen** (not one window, since you'll switch apps), and tick "Share sound" only if you need it (you don't for this).
3. More (...) > **Record on this computer**.
4. When you're done, End Meeting. Zoom converts the recording and drops an MP4 in `Documents\Zoom\` (the folder opens on its own).
5. Zoom local recordings are pretty small, usually well under 200 MB for 15 minutes.

**Option B: Windows Snipping Tool screen recording**
1. Open Snipping Tool, switch to the video camera icon (Record), click **New**.
2. Drag across the whole screen, make sure the **microphone** toggle is on (and system audio off), then Start. You get a 3 second countdown.
3. Stop from the little toolbar at the top, then Save. It saves an MP4 (usually under `Videos\Screen Recordings`).
4. Snipping Tool files run bigger than Zoom's, plan for a few hundred MB for 15 minutes.

**Avoid Xbox Game Bar (Win+Alt+R) for this one.** It records a single app window, so when you Alt+Tab from PowerPoint to Workbench it won't follow you.

## 6. Mic check and a 30-second test (don't skip this)

- [ ] Plug in the headset or mic you'll use. Settings > System > Sound > Input, check the right mic is picked and the level bar moves when you talk.
- [ ] Record a 30-second test with the real setup: say the first two sentences of the script on slide 1, Alt+Tab to Workbench, run Q1, Alt+Tab to Jupyter.
- [ ] Play it back. Check: your voice is clear and not too quiet, the slide text is readable, the Workbench query and results are readable, the mouse pointer shows up.
- [ ] Delete the test file so you don't upload the wrong one.

## 7. Record

- [ ] Start the recorder, then start the slide show (F5), take a breath, start talking.
- [ ] Follow `m5_speaker_script.md`. Glance at the clock marks: slide 10 by about 4:40, Workbench Q9 by about 8:30, Compass Q3 by about 10:50, Jupyter by about 11:50.
- [ ] If you flub a line, pause, and just say it again. Small stumbles are fine and sound human. If something breaks badly (MySQL error, kernel crash), stop and restart the recording rather than troubleshooting on camera.
- [ ] End on slide 11, say the closing line, stop recording.

## 8. After recording

- [ ] Watch it through once at 1.5x. Check the length is **under 15:00** (right-click the file > Properties > Details > Length).
- [ ] If it's over, trim dead air with **Clipchamp** (built into Windows 11): import, drag the ends or split and delete the slow parts, Export at 1080p (or 720p if the file's huge).
- [ ] Rename it `Houston_Milestone5_HomeRelay.mp4`.
- [ ] **File size for Canvas:** upload is slow for big files, and I couldn't confirm a size cap for this assignment. If the file is over roughly 500 MB, re-export at 720p in Clipchamp, a screen recording of slides and code still reads fine at 720p. Upload on a wired or strong connection and wait for Canvas to show the file attached before leaving the page.
- [ ] Don't submit yet if the combined Milestones 1 to 5 document isn't ready, both go in together.

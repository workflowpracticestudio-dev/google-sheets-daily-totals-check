# Google Sheets daily totals test data

Use this four-row fixture to test a Google Apps Script daily tally before you schedule it. The examples model a count log with an ID, a date, and a count. All values are fictional.

## Try it in Google Sheets

1. Import [`sample-counts.csv`](sample-counts.csv) into a blank test sheet at A1. Confirm the values in column B are dates and the values in column C are numbers.
2. Enter `=DATE(2027,1,4)` in E2 and `=DATE(2027,1,5)` in E3. Enter `=SUMIF($B$2:$B$6,E2,$C$2:$C$6)` in F2 and copy it to F3. Use semicolons in place of commas if your sheet locale requires them.
3. Check both daily totals against the first row below. Then copy A2:C2 to A6:C6 and compare the formula with your script. The formula includes the extra row, so the January 4 total rises to **130**. A script using the ID-once rule should still report **80**.

## Check your Apps Script output

Run these cases in a test spreadsheet. This example assumes that each ID represents one record and any conflict stops the run before the report is replaced.

| Case | Expected result |
| --- | --- |
| Four original rows | Jan 4: **80**, Jan 5: **110**, combined: **190** |
| Add an identical copy of A01 | Same totals, two report rows |
| Change the copied A01 count from 50 to 51 | Flag **A01**, stop the write, and keep the previous report |
| Remove the extra row and run twice | Same totals, still two report rows |

For the conflict case, save or note the previous report first. For the rerun case, check the actual output row count after both runs.

## Run the reference checks locally

From this folder, run `python3 check.py` (Windows: `py -3 check.py`). The script checks the reference totals and duplicate policy with the included CSV. To verify report writes and scheduling, apply the table above to your own Apps Script project.

## Try an alert rule with those totals

The Workflow Practice Studio free browser exercise lets you compare a daily count with an alert threshold. Try a target of **100**, first with **80**, then with **110**. Enter **0** at Gumroad to get the ZIP. After extracting it, open `START_HERE.html`. The exercise runs offline and sends no email.

- [Get the free alert-rule exercise](https://workflowstudio6.gumroad.com/l/p05-apps-script-preview?utm_source=github&utm_medium=repository&utm_campaign=p05-daily-totals-sample)
- [Read the Google Sheets walkthrough on DEV](https://dev.to/tsubasa_/test-your-google-sheets-daily-totals-before-scheduling-apps-script-3657)

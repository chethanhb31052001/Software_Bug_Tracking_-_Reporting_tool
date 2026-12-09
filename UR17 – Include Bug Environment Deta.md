**UR17 – Include Bug Environment Details**



**Objective**



To record the environment in which a software bug occurred, helping developers understand and reproduce the reported issue.



**Implementation**



\- Included an environment field in the bug reporting functionality.

\- Supported recording operating system, browser and device information.

\- Integrated environment information with the SQLite database.

\- Supported updating environment details in existing bug reports.



**Technologies Used**



Python, Flask and SQLite.



**Implementation Evidence**



\- main.py – Bug creation and editing functionality.

\- test\_main.py – Bug details and environment update test.



**Expected Outcome**



Users can record and update bug environment details to support bug investigation and reproduction.


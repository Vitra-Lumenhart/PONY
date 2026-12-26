# B red calibration R007R
Run bash gram.sh on Gram with the existing White Fang tunnel and R007J or K
relay. Requires Python 3, Pillow (temporary venv if missing), cc. No browser
automation, new camera connection, relay installation or service changes.
Reads the instrument script to prioritize the local relay, then requests
960x540 JPEGs from /b with the White Fang Origin. The relay allows a 1.6 s
age at serving. X-Frame is a Gram counter. Gaps are allowed. Increasing
counters alone cannot prove distinct sensor exposures or physical identity.
Only one relay contributes to the three-sample JSON. The C detector targets
white cores with red halos. Reference crops assume unchanged framing.
The result contains indoor imagery. Keep it private. Run bash gram.sh --test
for synthetic detector checks.

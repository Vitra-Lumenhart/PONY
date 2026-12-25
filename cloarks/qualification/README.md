# Cloarks A qualification 01

Run bash gram.sh from this directory on a Linux client with an existing SSH alias topgro (or supply another alias). Requires Python 3, user systemd on the server, Pillow and NumPy or venv with pip access. Uses the server's existing optics gateway on loopback port 8772. The gateway must report source_seq and arrival_s in the same monotonic clock as the observer. Verify the A mapping physically before attributing results.

The launcher starts a transient user service on the private IPv4 address reached over SSH. Any reachable peer can read candidate metadata without authentication. Use a trusted LAN. No images are served. Stop with ssh topgro 'systemctl --user stop pony-rag-a'. Logs via journalctl --user -u pony-rag-a on the server. Run python3 test.py for synthetic checks.

GET /rag/A.json on port 8793 returns the latest three sampled JPEG observations oldest first, or 503 during warmup or staleness. Each R, A or G entry lists candidate [x,y,area] in pixels from the top left. Null indicates excessive color coverage. Empty means no detections. Confirm LED identity separately with a known target. The transport test requires two disjoint windows. Sequence gaps are possible.

## Optional blank card preparation

Buy one dedicated 32 GB microSDHC card per camera and a reader. Keep the original card aside. Use an empty FAT32 partition. Inspect lsblk -f and run bash prepare.sh /path/to/mount on the client. Safely eject and reinsert into the reader to verify pony-light/ENABLED. With camera power disconnected insert the new card into A and power up. Restore the original card with power off if the existing feed depends on it.

This generates the Habitat opt-in marker only. It does not install a camera runtime, enable remote access or mirror observations by itself. See ../../habitat/README.md for the separate calibration archive. Live histories reside in server RAM. Camera boot and card persistence are unqualified.

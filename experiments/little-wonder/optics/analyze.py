"""Find bright regions in a local photo. Input stays on this computer."""
import argparse
import json
from PIL import Image, ImageOps
from field import W, H, light_analyze, np

cli = argparse.ArgumentParser(description=__doc__)
cli.add_argument('photo')
args = cli.parse_args()
with Image.open(args.photo) as source:
    photo = ImageOps.exif_transpose(source).convert('RGB')
    frame = ImageOps.fit(photo, (W, H), method=Image.Resampling.LANCZOS)
data = light_analyze(np.asarray(frame), W//2, H//2)
print(json.dumps(dict(crop_pixels=[W,H], coverage=data['coverage'],
                      bright_regions=data['sources']), indent=2))

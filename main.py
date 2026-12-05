# one-line-no-mercy-roast-your-wi-fi: one brutal Wi-Fi roast, written to entry.txt.
import os

output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
os.makedirs(output_dir, exist_ok=True)

roast = "My router lies like a terminal cancer diagnosis, flashing four green bars of pure, unadulterated fiction while loading Wikipedia in Morse code."

with open(os.path.join(output_dir, 'entry.txt'), 'w', encoding='utf-8', newline='') as f:
    f.write(roast)

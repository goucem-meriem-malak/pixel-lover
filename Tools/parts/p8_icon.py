

# ======================================================================= app icon files (Unity Player Settings > Icon)
def write_icons():
    if not os.path.exists(LOGO_SRC):
        return
    d = os.path.join(ROOT, 'Assets', 'Icons')
    os.makedirs(d, exist_ok=True)
    logo = Image.open(LOGO_SRC).convert('RGBA')
    # Transparent background everywhere. Crown at 58% so there is clear space around it.
    # Fresh file names (PixelLoveIcon*) so Unity cannot keep serving a cached older icon.
    for old in ('AppIcon.png', 'AppIcon_Foreground.png', 'AppIcon_Background.png'):
        for ext in ('', '.meta'):
            q = os.path.join(d, old + ext)
            if os.path.exists(q):
                os.remove(q)
    base = Image.new('RGBA', (512, 512), (0, 0, 0, 0))
    base.alpha_composite(logo.resize((300, 300), Image.NEAREST), (106, 106))
    base.save(os.path.join(d, 'PixelLoveIcon.png'))
    # adaptive layers (432x432; Android only shows the middle 66%, so the crown is 46% of the layer)
    fg = Image.new('RGBA', (432, 432), (0, 0, 0, 0))
    fg.alpha_composite(logo.resize((200, 200), Image.NEAREST), (116, 116))
    fg.save(os.path.join(d, 'PixelLoveIcon_Foreground.png'))
    Image.new('RGBA', (432, 432), (0, 0, 0, 0)).save(os.path.join(d, 'PixelLoveIcon_Background.png'))
    print('icons ok')

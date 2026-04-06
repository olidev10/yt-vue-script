from PIL import Image, ImageDraw, ImageFont, ImageFilter

THUMB_WIDTH = 1280
THUMB_HEIGHT = 720

def load_font(size, bold=False):
    font_paths = [
        "Anton-Regular.ttf",
        "BebasNeue-Regular.ttf",
        "Montserrat-ExtraBold.ttf",
        "Arial Bold.ttf",
        "arialbd.ttf",
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
        "C:/Windows/Fonts/arialbd.ttf"
    ]

    for path in font_paths:
        try:
            return ImageFont.truetype(path, size)
        except:
            continue

    raise Exception("Ajoute une vraie police .ttf dans le dossier du projet (Anton, BebasNeue ou Montserrat conseillé).")

def draw_centered_text(draw, text, y, font, fill, stroke_fill, stroke_width):
    bbox = draw.textbbox((0, 0), text, font=font, stroke_width=stroke_width)
    text_w = bbox[2] - bbox[0]
    x = (THUMB_WIDTH - text_w) / 2
    draw.text(
        (x, y),
        text,
        font=font,
        fill=fill,
        stroke_width=stroke_width,
        stroke_fill=stroke_fill
    )
    return x, text_w, bbox[3] - bbox[1]

def fit_main_font(draw, text, max_width, start_size=250, min_size=80):
    for size in range(start_size, min_size - 1, -4):
        font = load_font(size, bold=True)
        bbox = draw.textbbox((0, 0), text, font=font, stroke_width=max(4, size // 18))
        width = bbox[2] - bbox[0]
        if width <= max_width:
            return font, size
    return load_font(min_size, bold=True), min_size

def create_gradient_background(base_img):
    overlay = Image.new("RGBA", (THUMB_WIDTH, THUMB_HEIGHT), (0, 0, 0, 0))
    px = overlay.load()

    for y in range(THUMB_HEIGHT):
        alpha = int(140 * (y / THUMB_HEIGHT))
        for x in range(THUMB_WIDTH):
            px[x, y] = (10, 10, 25, alpha)

    base = base_img.convert("RGBA")
    return Image.alpha_composite(base, overlay)

def add_glow_text(base_img, text, y, font, glow_color, text_color, stroke_fill, stroke_width):
    glow_layer = Image.new("RGBA", (THUMB_WIDTH, THUMB_HEIGHT), (0, 0, 0, 0))
    glow_draw = ImageDraw.Draw(glow_layer)

    bbox = glow_draw.textbbox((0, 0), text, font=font, stroke_width=stroke_width)
    text_w = bbox[2] - bbox[0]
    x = (THUMB_WIDTH - text_w) / 2

    # glow
    glow_draw.text(
        (x, y),
        text,
        font=font,
        fill=glow_color,
        stroke_width=stroke_width,
        stroke_fill=glow_color
    )
    glow_layer = glow_layer.filter(ImageFilter.GaussianBlur(radius=18))

    result = Image.alpha_composite(base_img.convert("RGBA"), glow_layer)
    result_draw = ImageDraw.Draw(result)

    # texte net par-dessus
    result_draw.text(
        (x, y),
        text,
        font=font,
        fill=text_color,
        stroke_width=stroke_width,
        stroke_fill=stroke_fill
    )

    return result

def create_thumbnail(data):
    try:
        img = Image.open("background.jpg").convert("RGB")
        img = img.resize((THUMB_WIDTH, THUMB_HEIGHT))
    except:
        img = Image.new("RGB", (THUMB_WIDTH, THUMB_HEIGHT), color=(28, 30, 40))

    img = create_gradient_background(img)

    # voile sombre au centre pour lisibilité
    panel = Image.new("RGBA", (THUMB_WIDTH, THUMB_HEIGHT), (0, 0, 0, 0))
    panel_draw = ImageDraw.Draw(panel)
    panel_draw.rounded_rectangle(
        [90, 120, THUMB_WIDTH - 90, THUMB_HEIGHT - 90],
        radius=36,
        fill=(0, 0, 0, 95)
    )
    img = Image.alpha_composite(img, panel)

    draw = ImageDraw.Draw(img)

    top_text = data["top"]
    main_text = data["main"]
    bottom_text = data["bottom"]

    # Polices
    top_font = load_font(62, bold=True)
    bottom_font = load_font(54, bold=True)
    main_font, main_size = fit_main_font(draw, main_text, max_width=980, start_size=260, min_size=100)

    # Top line
    draw_centered_text(
        draw,
        top_text,
        150,
        top_font,
        fill=(255, 210, 70),          # jaune/or
        stroke_fill=(0, 0, 0),
        stroke_width=4
    )

    # Main number with glow
    img = add_glow_text(
        img,
        main_text,
        255,
        main_font,
        glow_color=(255, 120, 0, 180),   # orange glow
        text_color=(255, 255, 255),      # texte principal blanc
        stroke_fill=(25, 25, 25),
        stroke_width=max(5, main_size // 20)
    )

    draw = ImageDraw.Draw(img)

    # underline accent
    bbox_main = draw.textbbox((0, 0), main_text, font=main_font, stroke_width=max(5, main_size // 20))
    main_w = bbox_main[2] - bbox_main[0]
    line_x1 = (THUMB_WIDTH - main_w) / 2
    line_x2 = line_x1 + main_w
    line_y = 255 + (bbox_main[3] - bbox_main[1]) + 12

    draw.rounded_rectangle(
        [line_x1, line_y, line_x2, line_y + 14],
        radius=8,
        fill=(255, 90, 90)
    )

    # Bottom line
    draw_centered_text(
        draw,
        bottom_text,
        int(line_y + 40),
        bottom_font,
        fill=(170, 220, 255),         # bleu clair
        stroke_fill=(0, 0, 0),
        stroke_width=3
    )

    # petit badge style "prédiction"
    badge_font = load_font(34, bold=True)
    badge_text = "PRÉDICTION"
    badge_bbox = draw.textbbox((0, 0), badge_text, font=badge_font)
    badge_w = badge_bbox[2] - badge_bbox[0]
    badge_h = badge_bbox[3] - badge_bbox[1]

    badge_x = 100
    badge_y = 70

    draw.rounded_rectangle(
        [badge_x, badge_y, badge_x + badge_w + 36, badge_y + badge_h + 22],
        radius=18,
        fill=(255, 60, 60)
    )
    draw.text(
        (badge_x + 18, badge_y + 8),
        badge_text,
        font=badge_font,
        fill="white"
    )

    img = img.convert("RGB")
    img.save("current_thumbnail.jpg", quality=95)
    return "current_thumbnail.jpg"
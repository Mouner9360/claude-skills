from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
import os

# Constants
BG_COLOR = RGBColor(0x1A, 0x1A, 0x2E)
CARD_COLOR = RGBColor(0x25, 0x25, 0x3D)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
LIGHT_GRAY = RGBColor(0xCC, 0xCC, 0xCC)
ORANGE = RGBColor(0xFF, 0xA5, 0x00)
BLUE = RGBColor(0x64, 0xB5, 0xF6)
PURPLE = RGBColor(0xCE, 0x93, 0xD8)
GREEN = RGBColor(0x81, 0xC7, 0x84)
YELLOW = RGBColor(0xFF, 0xD5, 0x4F)
CYAN = RGBColor(0x4D, 0xD0, 0xE1)
RED_ACCENT = RGBColor(0xFF, 0x6B, 0x6B)

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

def set_slide_bg(slide, color=BG_COLOR):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color

def add_shape(slide, left, top, width, height, fill_color=CARD_COLOR, border_color=None):
    shape = slide.shapes.add_shape(1, left, top, width, height)  # MSO_SHAPE.RECTANGLE
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    if border_color:
        shape.line.color.rgb = border_color
        shape.line.width = Pt(1)
    else:
        shape.line.fill.background()
    return shape

def add_text_box(slide, left, top, width, height, text, font_size=14, color=WHITE, bold=False, alignment=PP_ALIGN.LEFT):
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(font_size)
    p.font.color.rgb = color
    p.font.bold = bold
    p.alignment = alignment
    return txBox

def add_paragraph(text_frame, text, font_size=12, color=WHITE, bold=False, space_before=0):
    p = text_frame.add_paragraph()
    p.text = text
    p.font.size = Pt(font_size)
    p.font.color.rgb = color
    p.font.bold = bold
    if space_before:
        p.space_before = Pt(space_before)
    return p

# ==================== SLIDE 1: TITLE / GOAL CARD ====================
slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank layout
set_slide_bg(slide)

add_text_box(slide, Inches(0.5), Inches(0.3), Inches(12), Inches(0.8),
             "MARK'S DIET PLAN — WEEK 2", font_size=32, color=WHITE, bold=True, alignment=PP_ALIGN.CENTER)
add_text_box(slide, Inches(0.5), Inches(1.0), Inches(12), Inches(0.5),
             "May 26 - June 1, 2026  |  Cutting Phase  |  East Brunswick, NJ", font_size=16, color=LIGHT_GRAY, alignment=PP_ALIGN.CENTER)

# Goal card
card = add_shape(slide, Inches(1.5), Inches(1.8), Inches(10.3), Inches(2.5), border_color=ORANGE)
tf = card.text_frame
tf.word_wrap = True
p = tf.paragraphs[0]
p.text = "YOUR GOAL: CUTTING"
p.font.size = Pt(24)
p.font.color.rgb = ORANGE
p.font.bold = True
p.alignment = PP_ALIGN.CENTER

add_paragraph(tf, "", font_size=8)
add_paragraph(tf, "Daily Calories: 2,260 kcal", font_size=18, color=WHITE, bold=True)
add_paragraph(tf, "Protein: 195g  |  Fat: 88g  |  Carbs: 172g", font_size=16, color=CYAN)
add_paragraph(tf, "Meals: Breakfast + Lunch + Snack + Dinner + Shake", font_size=14, color=LIGHT_GRAY, space_before=6)
add_paragraph(tf, "Water Target: 115 oz/day  |  Check-in: Monday, June 1", font_size=14, color=LIGHT_GRAY, space_before=4)
for p in tf.paragraphs[1:]:
    p.alignment = PP_ALIGN.CENTER

# Shake info card
card2 = add_shape(slide, Inches(1.5), Inches(4.6), Inches(5), Inches(1.2), border_color=PURPLE)
tf2 = card2.text_frame
tf2.word_wrap = True
p = tf2.paragraphs[0]
p.text = "DAILY SHAKE"
p.font.size = Pt(16)
p.font.color.rgb = PURPLE
p.font.bold = True
add_paragraph(tf2, "1 scoop whey protein + 10 oz water", font_size=13, color=WHITE)
add_paragraph(tf2, "120 cal | 25g P | 1g F | 3g C", font_size=12, color=LIGHT_GRAY)

# Snack info card
card3 = add_shape(slide, Inches(6.8), Inches(4.6), Inches(5), Inches(1.2), border_color=YELLOW)
tf3 = card3.text_frame
tf3.word_wrap = True
p = tf3.paragraphs[0]
p.text = "DAILY SNACK"
p.font.size = Pt(16)
p.font.color.rgb = YELLOW
p.font.bold = True
add_paragraph(tf3, "8 oz Greek yogurt + 2 oz blueberries + 1 tsp honey", font_size=13, color=WHITE)
add_paragraph(tf3, "160 cal | 23g P | 0g F | 16g C", font_size=12, color=LIGHT_GRAY)

# Hydration
add_text_box(slide, Inches(1.5), Inches(6.1), Inches(10.3), Inches(0.5),
             "Hydration: 115 oz/day  —  16 oz upon waking, 16 oz before each meal, +16 oz on workout days",
             font_size=13, color=CYAN, alignment=PP_ALIGN.CENTER)

# Footer
add_text_box(slide, Inches(0.5), Inches(6.8), Inches(12), Inches(0.5),
             "Mon-Tue: Leftover Days (use Week 1 leftovers)  |  Wed-Sun: Fresh Ingredients  |  Fatty Liver Friendly  |  T-Boosting Foods Included",
             font_size=11, color=LIGHT_GRAY, alignment=PP_ALIGN.CENTER)

# ==================== SLIDE 2: SHOPPING LIST ====================
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide)

add_text_box(slide, Inches(0.5), Inches(0.3), Inches(12), Inches(0.6),
             "SHOPPING LIST — Week of May 26  |  Total: ~$84  |  Budget: $120 (saving $36!)",
             font_size=24, color=WHITE, bold=True, alignment=PP_ALIGN.CENTER)

# Costco column
card = add_shape(slide, Inches(0.3), Inches(1.2), Inches(4.1), Inches(3.0), border_color=ORANGE)
tf = card.text_frame
tf.word_wrap = True
p = tf.paragraphs[0]
p.text = "COSTCO"
p.font.size = Pt(18)
p.font.color.rgb = ORANGE
p.font.bold = True
costco_items = [
    "Chicken breast (boneless) — 1.5 lbs — ~$4.50",
    "93% lean ground beef — 1.5 lbs — ~$8.50",
    "Ground turkey (93%) — 1.5 lbs — ~$6",
    "",
    "Subtotal: ~$19",
]
for item in costco_items:
    add_paragraph(tf, item, font_size=11, color=WHITE if item else LIGHT_GRAY, bold="Subtotal" in item)

# ShopRite column
card = add_shape(slide, Inches(4.6), Inches(1.2), Inches(4.1), Inches(5.8), border_color=BLUE)
tf = card.text_frame
tf.word_wrap = True
p = tf.paragraphs[0]
p.text = "SHOPRITE"
p.font.size = Pt(18)
p.font.color.rgb = BLUE
p.font.bold = True
shoprite_items = [
    "Salmon fillets — 3 pcs (6oz ea) — ~$14",
    "Broccoli crowns — 1.5 lbs — ~$3",
    "Asparagus — 2 bunches — ~$8",
    "Bell peppers — 4 pcs — ~$5",
    "Mushrooms — 8 oz — ~$2",
    "Snap peas — 8 oz — ~$3",
    "Baby spinach — 1 bag (10 oz) — ~$3",
    "Sweet potatoes — 2 lbs — ~$2.50",
    "Blueberries — 2 pints — ~$7",
    "Avocados — 3 pcs — ~$4",
    "Dill — 1 jar — ~$3",
    "",
    "Subtotal: ~$55",
]
for item in shoprite_items:
    add_paragraph(tf, item, font_size=11, color=WHITE if item else LIGHT_GRAY, bold="Subtotal" in item)

# Walmart column
card = add_shape(slide, Inches(8.9), Inches(1.2), Inches(4.1), Inches(3.0), border_color=YELLOW)
tf = card.text_frame
tf.word_wrap = True
p = tf.paragraphs[0]
p.text = "WALMART"
p.font.size = Pt(18)
p.font.color.rgb = YELLOW
p.font.bold = True
walmart_items = [
    "Greek yogurt (32 oz) — 2 tubs — ~$10",
    "",
    "Subtotal: ~$10",
]
for item in walmart_items:
    add_paragraph(tf, item, font_size=11, color=WHITE if item else LIGHT_GRAY, bold="Subtotal" in item)

# Already have section
card = add_shape(slide, Inches(0.3), Inches(4.5), Inches(4.1), Inches(2.5), border_color=GREEN)
tf = card.text_frame
tf.word_wrap = True
p = tf.paragraphs[0]
p.text = "ALREADY HAVE (No Purchase Needed)"
p.font.size = Pt(14)
p.font.color.rgb = GREEN
p.font.bold = True
have_items = [
    "Oats, Walnuts, Whey protein, Brown rice",
    "Olive oil, Sesame oil, Soy sauce, Honey",
    "Paprika, Pepper, Cheese, Onions, Garlic",
    "Ginger, Lemons",
    "Leftover proteins (Mon-Tue meals)",
    "Leftover veggies & sweet potatoes",
]
for item in have_items:
    add_paragraph(tf, item, font_size=11, color=LIGHT_GRAY)

# Grand total
card = add_shape(slide, Inches(8.9), Inches(4.5), Inches(4.1), Inches(1.5), border_color=CYAN)
tf = card.text_frame
tf.word_wrap = True
p = tf.paragraphs[0]
p.text = "GRAND TOTAL: ~$84"
p.font.size = Pt(22)
p.font.color.rgb = CYAN
p.font.bold = True
p.alignment = PP_ALIGN.CENTER
add_paragraph(tf, "$36 under budget!", font_size=16, color=GREEN, bold=True)
tf.paragraphs[-1].alignment = PP_ALIGN.CENTER

# ==================== SLIDE 3: PREP DAY ====================
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide)

add_text_box(slide, Inches(0.5), Inches(0.3), Inches(12), Inches(0.6),
             "PREP DAY INSTRUCTIONS", font_size=28, color=WHITE, bold=True, alignment=PP_ALIGN.CENTER)
add_text_box(slide, Inches(0.5), Inches(0.85), Inches(12), Inches(0.4),
             "Sunday: Portion leftovers for Mon-Tue  |  Wednesday Evening: Cook fresh for Wed-Sun",
             font_size=14, color=LIGHT_GRAY, alignment=PP_ALIGN.CENTER)

# Column 1: Proteins
card = add_shape(slide, Inches(0.3), Inches(1.5), Inches(4.1), Inches(5.3), border_color=RED_ACCENT)
tf = card.text_frame
tf.word_wrap = True
p = tf.paragraphs[0]
p.text = "PROTEINS"
p.font.size = Pt(18)
p.font.color.rgb = RED_ACCENT
p.font.bold = True

protein_steps = [
    "SUNDAY (Leftovers):",
    "1. Portion leftover chicken into 2 containers (Mon lunch, Tue dinner)",
    "2. Portion leftover beef (Mon dinner)",
    "3. Portion leftover salmon (Tue lunch)",
    "4. Portion leftover turkey (Mon breakfast bowl)",
    "",
    "WEDNESDAY (Fresh Cook):",
    "5. Bake chicken breasts (1.5 lbs) — 400°F, 22-25 min. Slice when cool.",
    "6. Brown ground beef (1.5 lbs) with garlic, onion, ginger",
    "7. Cook turkey: half crumbled (breakfast bowls), half into meatballs (bake 400°F, 18 min)",
    "8. Salmon — keep raw, bake fresh Thu/Sun",
]
for step in protein_steps:
    color = ORANGE if step.startswith("SUNDAY") or step.startswith("WEDNESDAY") else WHITE
    bold = step.startswith("SUNDAY") or step.startswith("WEDNESDAY")
    add_paragraph(tf, step, font_size=10, color=color, bold=bold, space_before=2)

# Column 2: Carbs & Veggies
card = add_shape(slide, Inches(4.6), Inches(1.5), Inches(4.1), Inches(5.3), border_color=GREEN)
tf = card.text_frame
tf.word_wrap = True
p = tf.paragraphs[0]
p.text = "CARBS & VEGGIES"
p.font.size = Pt(18)
p.font.color.rgb = GREEN
p.font.bold = True

carb_steps = [
    "SUNDAY:",
    "1. Portion leftover rice, sweet potatoes, veggies for Mon-Tue",
    "",
    "WEDNESDAY:",
    "2. Cook brown rice (big batch if needed — you have dry rice)",
    "3. Roast sweet potatoes — 400°F, 40-45 min, cube when cool",
    "4. Roast broccoli — 425°F, 15-18 min",
    "5. Roast asparagus — 425°F, 15 min",
    "6. Saute ALL mushrooms with garlic — store COOKED ONLY",
    "7. Slice bell peppers (store raw — they hold fine)",
    "8. Wash and portion spinach",
]
for step in carb_steps:
    color = ORANGE if step.startswith("SUNDAY") or step.startswith("WEDNESDAY") else WHITE
    bold = step.startswith("SUNDAY") or step.startswith("WEDNESDAY") or "ALL mushrooms" in step
    add_paragraph(tf, step, font_size=10, color=color, bold=bold, space_before=2)

# Column 3: Assembly & Storage
card = add_shape(slide, Inches(8.9), Inches(1.5), Inches(4.1), Inches(5.3), border_color=CYAN)
tf = card.text_frame
tf.word_wrap = True
p = tf.paragraphs[0]
p.text = "ASSEMBLY & STORAGE"
p.font.size = Pt(18)
p.font.color.rgb = CYAN
p.font.bold = True

assembly_steps = [
    "SUNDAY ASSEMBLY:",
    "- Portion Mon-Tue meals from leftovers into labeled containers",
    "- Prep Mon overnight oats jar",
    "",
    "WEDNESDAY ASSEMBLY:",
    "- Portion breakfast turkey bowls (Thu/Sat) into containers",
    "- Prep overnight oats jars (Wed/Fri/Sun)",
    "- Portion Wed-Fri meals into containers",
    "",
    "STORAGE:",
    "- Fridge: First 3 days of meals",
    "- Freezer: Remaining days",
    "- Thaw frozen meals the night before",
    "",
    "EQUIPMENT:",
    "- 14+ meal prep containers",
    "- 4 mason jars (overnight oats)",
    "- 2 baking sheets",
    "- Large skillet/wok",
]
for step in assembly_steps:
    color = ORANGE if "SUNDAY" in step or "WEDNESDAY" in step else (CYAN if "STORAGE" in step or "EQUIPMENT" in step else WHITE)
    bold = any(k in step for k in ["SUNDAY", "WEDNESDAY", "STORAGE", "EQUIPMENT"])
    add_paragraph(tf, step, font_size=10, color=color, bold=bold, space_before=2)

# ==================== SLIDES 4-10: DAILY MEALS ====================
days_data = [
    {
        "day": "MONDAY", "tag": "LEFTOVER DAY",
        "breakfast": ("Overnight Protein Oats", "2 oz oats + 1 scoop whey + 6 oz water\n3 oz blueberries + 0.75 oz walnuts", "540 | 40P | 16F | 55C"),
        "lunch": ("Leftover Chicken & Sweet Potato Bowl", "8 oz chicken, 6 oz sweet potato\n4 oz broccoli, 2 oz avocado, 1 tsp olive oil", "750 | 58P | 28F | 62C"),
        "snack": ("Greek Yogurt Bowl", "8 oz plain nonfat Greek yogurt\n2 oz blueberries + 1 tsp honey", "160 | 23P | 0F | 16C"),
        "dinner": ("Leftover Beef & Rice Stir-Fry", "7 oz ground beef, garlic, ginger\n5 oz rice, 3 oz spinach, 3 oz peppers\n1 tbsp olive oil, soy sauce", "740 | 52P | 30F | 58C"),
        "totals": "2,310 cal | 198g P | 75g F | 194g C"
    },
    {
        "day": "TUESDAY", "tag": "LEFTOVER DAY",
        "breakfast": ("Turkey & Sweet Potato Reheat Bowl", "5 oz turkey + 5 oz sweet potato\n2 oz pepper, 1 oz onion, garlic, paprika\nMicrowave only", "540 | 42P | 18F | 48C"),
        "lunch": ("Leftover Salmon & Rice Plate", "6 oz salmon (lemon, garlic, dill)\n5 oz brown rice, 4 oz asparagus\n1 tsp olive oil", "730 | 50P | 26F | 62C"),
        "snack": ("Greek Yogurt Bowl", "8 oz plain nonfat Greek yogurt\n2 oz blueberries + 1 tsp honey", "160 | 23P | 0F | 16C"),
        "dinner": ("Leftover Chicken & Veggie Bowl", "8 oz chicken, 5 oz sweet potato\n4 oz broccoli, 2 oz mushrooms\ngarlic, ginger, 1 tsp olive oil", "710 | 58P | 20F | 64C"),
        "totals": "2,260 cal | 198g P | 65g F | 193g C"
    },
    {
        "day": "WEDNESDAY", "tag": "FRESH",
        "breakfast": ("Overnight Protein Oats", "2 oz oats + 1 scoop whey + 6 oz water\n3 oz blueberries + 0.75 oz walnuts", "540 | 40P | 16F | 55C"),
        "lunch": ("Chicken & Sweet Potato Bowl", "8 oz chicken (garlic, ginger, paprika)\n6 oz sweet potato, 4 oz broccoli\n2 oz avocado, 1 tsp olive oil", "750 | 58P | 28F | 62C"),
        "snack": ("Greek Yogurt Bowl", "8 oz plain nonfat Greek yogurt\n2 oz blueberries + 1 tsp honey", "160 | 23P | 0F | 16C"),
        "dinner": ("Beef & Brown Rice Stir-Fry", "7 oz ground beef, garlic, ginger, onion\n5 oz rice, 3 oz spinach, 3 oz peppers\n1 tbsp olive oil, soy sauce, sesame oil", "740 | 52P | 30F | 58C"),
        "totals": "2,310 cal | 198g P | 75g F | 194g C"
    },
    {
        "day": "THURSDAY", "tag": "FRESH",
        "breakfast": ("Turkey & Sweet Potato Reheat Bowl", "5 oz turkey + 5 oz sweet potato\n2 oz pepper, 1 oz onion, garlic, paprika\nMicrowave only", "540 | 42P | 18F | 48C"),
        "lunch": ("Salmon & Rice Plate", "6 oz salmon (lemon, garlic, dill)\n5 oz brown rice, 4 oz asparagus\n1 tsp olive oil", "730 | 50P | 26F | 62C"),
        "snack": ("Greek Yogurt Bowl", "8 oz plain nonfat Greek yogurt\n2 oz blueberries + 1 tsp honey", "160 | 23P | 0F | 16C"),
        "dinner": ("Turkey Meatballs + Sweet Potato", "5 turkey meatballs (~7 oz)\n7 oz sweet potato, 4 oz broccoli\ngarlic, 1 tsp olive oil", "720 | 54P | 22F | 68C"),
        "totals": "2,270 cal | 194g P | 67g F | 197g C"
    },
    {
        "day": "FRIDAY", "tag": "FRESH",
        "breakfast": ("Overnight Protein Oats", "2 oz oats + 1 scoop whey + 6 oz water\n3 oz blueberries + 0.75 oz walnuts", "540 | 40P | 16F | 55C"),
        "lunch": ("Beef & Rice Bowl", "7 oz ground beef, garlic, onion, ginger\n5 oz rice, 3 oz spinach, 3 oz peppers\n1 tsp olive oil", "740 | 52P | 30F | 60C"),
        "snack": ("Greek Yogurt Bowl", "8 oz plain nonfat Greek yogurt\n2 oz blueberries + 1 tsp honey", "160 | 23P | 0F | 16C"),
        "dinner": ("Chicken Stir-Fry", "8 oz chicken, 5 oz rice\n3 oz snap peas, 3 oz mushrooms\ngarlic, ginger, 1 tsp sesame oil, soy sauce", "720 | 58P | 20F | 66C"),
        "totals": "2,280 cal | 198g P | 67g F | 200g C"
    },
    {
        "day": "SATURDAY", "tag": "FRESH",
        "breakfast": ("Turkey & Sweet Potato Reheat Bowl", "5 oz turkey + 5 oz sweet potato\n2 oz pepper, 1 oz onion, garlic, paprika\nMicrowave only", "540 | 42P | 18F | 48C"),
        "lunch": ("Chicken & Rice Plate", "8 oz chicken, 5 oz rice\n4 oz asparagus, 2 oz avocado\ngarlic, lemon", "750 | 60P | 26F | 60C"),
        "snack": ("Greek Yogurt Bowl", "8 oz plain nonfat Greek yogurt\n2 oz blueberries + 1 tsp honey", "160 | 23P | 0F | 16C"),
        "dinner": ("Beef Stuffed Peppers", "7 oz ground beef, garlic, onion, ginger\n3.5 oz rice in 2 large bell peppers\n1 oz low-fat cheese", "710 | 54P | 26F | 58C"),
        "totals": "2,280 cal | 204g P | 71g F | 185g C"
    },
    {
        "day": "SUNDAY", "tag": "FRESH",
        "breakfast": ("Overnight Protein Oats", "2 oz oats + 1 scoop whey + 6 oz water\n3 oz blueberries + 0.75 oz walnuts", "540 | 40P | 16F | 55C"),
        "lunch": ("Salmon & Veggie Plate", "6 oz salmon, lemon, garlic, 1 tsp olive oil\n5 oz brown rice\n3 oz broccoli, 3 oz bell pepper", "730 | 50P | 26F | 62C"),
        "snack": ("Greek Yogurt Bowl", "8 oz plain nonfat Greek yogurt\n2 oz blueberries + 1 tsp honey", "160 | 23P | 0F | 16C"),
        "dinner": ("Turkey Meatballs + Rice & Veggies", "5 turkey meatballs (~7 oz)\n5 oz rice, 4 oz asparagus, 2 oz spinach\ngarlic, 1 tsp olive oil", "720 | 54P | 22F | 66C"),
        "totals": "2,270 cal | 192g P | 65g F | 202g C"
    },
]

for day_data in days_data:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide)

    tag_color = RED_ACCENT if "LEFTOVER" in day_data["tag"] else GREEN
    add_text_box(slide, Inches(0.5), Inches(0.3), Inches(8), Inches(0.6),
                 day_data["day"], font_size=28, color=WHITE, bold=True)
    add_text_box(slide, Inches(9), Inches(0.35), Inches(4), Inches(0.5),
                 day_data["tag"], font_size=16, color=tag_color, bold=True, alignment=PP_ALIGN.RIGHT)

    # Breakfast card
    meals = [
        ("BREAKFAST", day_data["breakfast"], ORANGE, Inches(0.3), Inches(1.2)),
        ("LUNCH", day_data["lunch"], BLUE, Inches(3.5), Inches(1.2)),
        ("SNACK", day_data["snack"], YELLOW, Inches(6.7), Inches(1.2)),
        ("DINNER", day_data["dinner"], GREEN, Inches(9.9), Inches(1.2)),
    ]

    for label, (name, ingredients, macros), color, left, top in meals:
        card = add_shape(slide, left, top, Inches(3.0), Inches(4.5), border_color=color)
        tf = card.text_frame
        tf.word_wrap = True

        p = tf.paragraphs[0]
        p.text = label
        p.font.size = Pt(14)
        p.font.color.rgb = color
        p.font.bold = True

        add_paragraph(tf, name, font_size=13, color=WHITE, bold=True, space_before=8)
        add_paragraph(tf, "", font_size=6)

        for line in ingredients.split("\n"):
            add_paragraph(tf, line, font_size=10, color=LIGHT_GRAY, space_before=2)

        add_paragraph(tf, "", font_size=6)
        add_paragraph(tf, macros, font_size=11, color=CYAN, bold=True, space_before=4)

    # Daily totals + shake
    add_text_box(slide, Inches(0.3), Inches(6.0), Inches(8), Inches(0.4),
                 f"DAILY TOTAL (incl. shake): {day_data['totals']}",
                 font_size=14, color=CYAN, bold=True)
    add_text_box(slide, Inches(0.3), Inches(6.4), Inches(8), Inches(0.3),
                 "+ Shake: 120 cal | 25P | 1F | 3C", font_size=11, color=PURPLE)
    add_text_box(slide, Inches(0.3), Inches(6.75), Inches(8), Inches(0.3),
                 "Water: 115 oz  |  16 oz upon waking, 16 oz before each meal",
                 font_size=11, color=LIGHT_GRAY)

# ==================== SLIDE 11: SUPPLEMENTS & SPECIAL FOODS ====================
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide)

add_text_box(slide, Inches(0.5), Inches(0.3), Inches(12), Inches(0.6),
             "SUPPLEMENTS & SPECIAL FOODS", font_size=28, color=WHITE, bold=True, alignment=PP_ALIGN.CENTER)

# Supplements card
card = add_shape(slide, Inches(0.3), Inches(1.2), Inches(4.1), Inches(4.5), border_color=PURPLE)
tf = card.text_frame
tf.word_wrap = True
p = tf.paragraphs[0]
p.text = "SUPPLEMENTS"
p.font.size = Pt(18)
p.font.color.rgb = PURPLE
p.font.bold = True

supps = [
    ("Whey Protein", "In plan — daily shake"),
    ("Vitamin D3", "2,000-4,000 IU/day"),
    ("Omega-3 Fish Oil", "2g/day — supports fatty liver"),
    ("Magnesium Glycinate", "400mg before bed"),
    ("Zinc", "15-30mg/day — T support"),
]
for name, desc in supps:
    add_paragraph(tf, "", font_size=4)
    add_paragraph(tf, name, font_size=13, color=WHITE, bold=True, space_before=6)
    add_paragraph(tf, desc, font_size=11, color=LIGHT_GRAY)

add_paragraph(tf, "", font_size=6)
add_paragraph(tf, "Consult your doctor before starting any supplement.", font_size=10, color=YELLOW)

# T-Boosting Foods card
card = add_shape(slide, Inches(4.6), Inches(1.2), Inches(4.1), Inches(4.5), border_color=ORANGE)
tf = card.text_frame
tf.word_wrap = True
p = tf.paragraphs[0]
p.text = "T-BOOSTING FOODS"
p.font.size = Pt(18)
p.font.color.rgb = ORANGE
p.font.bold = True

t_foods = [
    "Salmon 3x/week — Vitamin D + Omega-3",
    "Lean Beef 3x/week — Zinc + B vitamins",
    "Garlic & Onion — every meal",
    "Ginger — in stir-fries",
    "Spinach — throughout week (Magnesium)",
    "Mushrooms — pre-cooked on prep day",
    "Avocado 3x/week — healthy fats",
    "Olive Oil — daily (monounsaturated fats)",
    "Walnuts — in overnight oats",
]
for food in t_foods:
    add_paragraph(tf, food, font_size=11, color=WHITE, space_before=4)

# Fatty Liver card
card = add_shape(slide, Inches(8.9), Inches(1.2), Inches(4.1), Inches(4.5), border_color=GREEN)
tf = card.text_frame
tf.word_wrap = True
p = tf.paragraphs[0]
p.text = "FATTY LIVER NOTES"
p.font.size = Pt(18)
p.font.color.rgb = GREEN
p.font.bold = True

liver_notes = [
    "Lean proteins throughout the week",
    "Omega-3 from salmon 3x/week",
    "High fiber: oats, brown rice, sweet potatoes, veggies",
    "No added sugars (except 1 tsp honey in yogurt)",
    "Minimal saturated fat",
    "Cruciferous veggies: broccoli throughout",
    "Garlic in every meal — liver support",
    "",
    "Key: Omega-3 + fiber + lean protein = liver-friendly cutting plan",
]
for note in liver_notes:
    add_paragraph(tf, note, font_size=11, color=WHITE if note else LIGHT_GRAY, space_before=4)

# Reminder
add_text_box(slide, Inches(0.3), Inches(6.0), Inches(12.5), Inches(0.8),
             "REMINDER: Please get a scale this week! Next check-in: Monday, June 1st.  |  Questions? Reach out anytime.",
             font_size=14, color=CYAN, bold=True, alignment=PP_ALIGN.CENTER)

# Save
output_dir = os.path.expanduser("~/Desktop")
output_path = os.path.join(output_dir, "Mark_Diet_Plan_Week2.pptx")
prs.save(output_path)
print(f"Presentation saved to: {output_path}")

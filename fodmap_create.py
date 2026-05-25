from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable, KeepTogether
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.lib.enums import TA_LEFT, TA_CENTER

OUTPUT = "./FODMAP_Food_Guide.pdf"

# Color palette
GREEN_DARK  = colors.HexColor("#27500A")
GREEN_MID   = colors.HexColor("#639922")
GREEN_LIGHT = colors.HexColor("#EAF3DE")
AMBER_DARK  = colors.HexColor("#633806")
AMBER_MID   = colors.HexColor("#EF9F27")
AMBER_LIGHT = colors.HexColor("#FAEEDA")
RED_DARK    = colors.HexColor("#791F1F")
RED_MID     = colors.HexColor("#E24B4A")
RED_LIGHT   = colors.HexColor("#FCEBEB")
GRAY_BG     = colors.HexColor("#F1EFE8")
GRAY_TEXT   = colors.HexColor("#5F5E5A")
BLACK       = colors.HexColor("#2C2C2A")
WHITE       = colors.white
BORDER      = colors.HexColor("#D3D1C7")

doc = SimpleDocTemplate(
    OUTPUT, pagesize=letter,
    leftMargin=0.7*inch, rightMargin=0.7*inch,
    topMargin=0.7*inch, bottomMargin=0.7*inch,
    title="FODMAP Food Guide", author="Low-FODMAP Guide"
)

styles = getSampleStyleSheet()

def s(name, **kw):
    return ParagraphStyle(name, **kw)

title_style = s("Title2", fontSize=26, fontName="Helvetica-Bold", textColor=BLACK,
                leading=32, spaceAfter=4, alignment=TA_CENTER)
subtitle_style = s("Sub", fontSize=12, fontName="Helvetica", textColor=GRAY_TEXT,
                   leading=16, spaceAfter=2, alignment=TA_CENTER)
cat_style = s("Cat", fontSize=14, fontName="Helvetica-Bold", textColor=BLACK,
              leading=18, spaceBefore=14, spaceAfter=6)
food_name_safe    = s("FNS", fontSize=10, fontName="Helvetica-Bold", textColor=GREEN_DARK, leading=13)
food_name_caution = s("FNC", fontSize=10, fontName="Helvetica-Bold", textColor=AMBER_DARK, leading=13)
food_name_avoid   = s("FNA", fontSize=10, fontName="Helvetica-Bold", textColor=RED_DARK,   leading=13)
detail_style      = s("Det", fontSize=9,  fontName="Helvetica", textColor=GRAY_TEXT, leading=12)
tip_style         = s("Tip", fontSize=8,  fontName="Helvetica-Oblique", textColor=GRAY_TEXT, leading=11)
legend_style      = s("Leg", fontSize=9,  fontName="Helvetica", textColor=BLACK, leading=12)
note_style        = s("Note", fontSize=9, fontName="Helvetica", textColor=GRAY_TEXT, leading=13, spaceAfter=4)
section_intro     = s("SI", fontSize=10, fontName="Helvetica", textColor=GRAY_TEXT, leading=14, spaceAfter=8)

data = {
    "Fruits": [
        ("Banana (firm/unripe)", "safe", "Low FODMAP. Ripe bananas are borderline — keep to 1/3 of a medium banana if very ripe.", "The riper, the higher the fructose."),
        ("Blueberries", "safe", "Safe in portions up to 1/4 cup (40 g). A common smoothie staple.", None),
        ("Cantaloupe / rockmelon", "safe", "Safe up to 3/4 cup diced. One of the few melons that's low FODMAP.", None),
        ("Clementines / mandarins", "safe", "One medium fruit (75 g) is fine. Citrus generally tolerated well.", None),
        ("Grapes", "safe", "Up to 10 grapes (150 g). Both red and green are safe.", None),
        ("Kiwi fruit", "safe", "Two medium kiwis are low FODMAP. Green or gold varieties both work.", None),
        ("Lemon & lime (juice)", "safe", "Juice is safe in normal culinary amounts. Zest is also fine.", None),
        ("Orange", "safe", "One medium orange (130 g) is safe. Juice should be limited.", None),
        ("Papaya / pawpaw", "safe", "Up to 1 cup (140 g). Rich in digestive enzymes.", None),
        ("Pineapple", "safe", "Up to 1 cup fresh cubes (140 g). Canned in juice is also fine.", None),
        ("Raspberries", "safe", "Up to 10 berries (60 g). A great topping for oats or yoghurt.", None),
        ("Strawberries", "safe", "Up to 10 medium berries (150 g). One of the most versatile safe fruits.", None),
        ("Tomato (common)", "safe", "One medium tomato (75 g) is fine. Cherry tomatoes: up to 5.", None),
        ("Avocado", "caution", "1/8 of a whole avocado (30 g) is safe; larger portions are high in sorbitol.", "Stick to a small scraping on toast."),
        ("Cherries", "avoid", "Very high in sorbitol. Even small amounts can trigger symptoms.", None),
        ("Apple (all types)", "avoid", "High in fructose and sorbitol. Includes Fuji, Gala, Granny Smith, etc.", None),
        ("Pear", "avoid", "One of the highest-FODMAP fruits. High fructose and sorbitol.", None),
        ("Mango", "avoid", "High in excess fructose. A small sliver (40 g) is borderline.", None),
        ("Watermelon", "avoid", "High in fructose and mannitol. Despite being mostly water, it's a trigger.", None),
        ("Peach / nectarine", "avoid", "High in excess fructose and sorbitol.", None),
        ("Plum / prune", "avoid", "Very high in sorbitol. Prunes especially so.", None),
        ("Dried fruit (dates, figs, raisins)", "avoid", "Concentrated fructose and sorbitol. Raisins, sultanas, dates all problematic.", None),
    ],
    "Vegetables": [
        ("Bean sprouts", "safe", "Up to 1 cup. Great in stir-fries and salads.", None),
        ("Bell pepper / capsicum", "safe", "Red, green, or yellow — all safe. Rich in vitamin C.", None),
        ("Bok choy / pak choy", "safe", "Up to 1 cup. An excellent leafy green for low-FODMAP cooking.", None),
        ("Broccoli (heads only)", "safe", "Heads up to 1/2 cup — the stalk is higher in FODMAPs. Keep portions modest.", None),
        ("Carrot", "safe", "Any amount — no FODMAP issues. A reliable everyday vegetable.", None),
        ("Chives (fresh)", "safe", "A great allium-free substitute for onion flavour.", None),
        ("Corn / maize (fresh)", "safe", "Half a cob or 1/2 cup kernels. Canned or frozen is fine too.", None),
        ("Cucumber", "safe", "Any amount. Refreshing and totally safe.", None),
        ("Eggplant / aubergine", "safe", "Up to 1 cup (75 g). Great roasted or grilled.", None),
        ("Green beans", "safe", "Up to 15 beans (75 g). A versatile low-FODMAP veg.", None),
        ("Kale", "safe", "Up to 1 cup chopped. One of the best leafy greens on this diet.", None),
        ("Lettuce (all types)", "safe", "Any amount — iceberg, romaine, butter, rocket all safe.", None),
        ("Parsnip", "safe", "Up to 1/2 cup. Roasts beautifully as a potato substitute.", None),
        ("Potato (white/red)", "safe", "Any amount when plain. Chips, wedges, mash all fine.", None),
        ("Pumpkin / butternut squash", "safe", "Up to 1/4 cup (45 g). Sweet potato is separate — see caution.", None),
        ("Spinach (baby)", "safe", "Up to 1 cup packed. Mature spinach has a slightly higher FODMAP load.", None),
        ("Zucchini / courgette", "safe", "Up to 1/2 medium zucchini (65 g).", None),
        ("Sweet potato", "caution", "1/2 cup (70 g) is the limit — higher amounts become high in mannitol.", "Weigh portions carefully."),
        ("Beetroot", "caution", "2-3 slices (30 g max). High in FODMAPs in larger amounts.", None),
        ("Onion (all types)", "avoid", "Very high in fructans. White, red, brown, spring/green onion tops — all problematic. Even onion powder.", None),
        ("Garlic", "avoid", "Extremely high in fructans. Even small amounts matter. Garlic-infused oil is usually safe.", None),
        ("Leek (leaves)", "avoid", "High in fructans. The green tops are the worst offender.", None),
        ("Asparagus", "avoid", "High in fructans and fructose. A common trigger.", None),
        ("Cauliflower", "avoid", "High in mannitol. Despite being popular as a 'healthy' sub, it's a trigger food.", None),
        ("Mushrooms", "avoid", "High in polyols (mannitol). Button, portobello, shiitake all problematic.", None),
        ("Artichoke", "avoid", "Globe artichoke is one of the highest-FODMAP vegetables known.", None),
        ("Peas / snow peas", "avoid", "High in fructans and GOS. Very small amounts (5 pods) may be okay.", None),
        ("Celery", "avoid", "High in mannitol and fructose at larger portions.", None),
    ],
    "Grains & Bread": [
        ("White rice", "safe", "One of the best staples on a low-FODMAP diet. Any amount.", None),
        ("Brown rice", "safe", "Also safe. Rice cakes and rice noodles are similarly fine.", None),
        ("Quinoa", "safe", "Up to 1 cup cooked. A great high-protein grain alternative.", None),
        ("Oats (rolled)", "safe", "Up to 1/2 cup dry (52 g). Oat milk in small amounts is also usually fine.", None),
        ("Gluten-free bread", "safe", "Most GF breads are low FODMAP — check for honey, apple juice, or high-FODMAP flours.", None),
        ("Sourdough wheat bread", "safe", "Long-fermented sourdough reduces fructan content significantly. Max 2 slices.", "Must be proper long-fermented sourdough, not 'sourdough flavoured'."),
        ("Corn tortillas", "safe", "Pure corn tortillas are fine. Check ingredients for wheat or onion/garlic.", None),
        ("Rice pasta / noodles", "safe", "Any amount. A reliable wheat-free pasta swap.", None),
        ("Polenta / cornmeal", "safe", "Any amount plain. Good as a side or porridge substitute.", None),
        ("Regular wheat bread", "avoid", "High in fructans. Includes white, wholemeal, multigrain if wheat-based.", None),
        ("Rye bread / crackers", "avoid", "Very high in fructans — often worse than wheat.", None),
        ("Wheat pasta", "avoid", "High in fructans. Switch to rice, corn, or quinoa-based pasta.", None),
        ("Couscous", "avoid", "Wheat-based and high in fructans. Quinoa is a good swap.", None),
        ("Barley", "avoid", "High in fructans. Often hidden in soups and broths.", None),
    ],
    "Dairy & Alternatives": [
        ("Lactose-free milk", "safe", "Widely available. Tastes identical to regular milk.", None),
        ("Almond milk (unsweetened)", "safe", "A good dairy-free alternative. Check for added inulin or chicory root.", None),
        ("Hard cheese (cheddar, parmesan)", "safe", "Naturally very low in lactose. Most hard and aged cheeses are safe.", None),
        ("Brie & camembert", "safe", "Soft ripened cheeses are low in lactose. Fine in normal serving sizes.", None),
        ("Feta cheese", "safe", "Low lactose. Great in salads and Mediterranean cooking.", None),
        ("Butter", "safe", "Any amount — essentially lactose-free due to the high fat content.", None),
        ("Lactose-free yoghurt", "safe", "Plain variety is best. Flavoured may contain HFCS or fruit pulp.", None),
        ("Coconut milk (canned)", "safe", "Up to 1/2 cup. Full-fat canned is better tolerated than carton.", None),
        ("Cream / sour cream", "caution", "Small amounts (1-2 tbsp) may be tolerated; larger amounts can be problematic.", "Creme fraiche is similar — keep portions small."),
        ("Ricotta cheese", "caution", "2 tbsp (40 g) is borderline. Not as low-lactose as hard cheeses.", None),
        ("Regular cow's milk", "avoid", "High in lactose. Whole, semi-skimmed, skimmed all the same.", None),
        ("Regular yoghurt", "avoid", "High in lactose. Even Greek yoghurt (not lactose-free) is problematic in large servings.", None),
        ("Ice cream", "avoid", "High in lactose and often contains HFCS or chicory. Lactose-free alternatives work well.", None),
        ("Soy milk (regular)", "avoid", "Made from whole soybeans — high in GOS. Soy protein-based soy milk is fine.", None),
    ],
    "Protein": [
        ("Chicken", "safe", "All cuts — breast, thigh, drumstick. Season without onion or garlic.", None),
        ("Beef", "safe", "All cuts. Ground beef, steak, roast all fine plain.", None),
        ("Pork", "safe", "Including bacon and ham — check for added onion/garlic in processed meats.", None),
        ("Lamb", "safe", "Any cut. A common protein in Middle Eastern low-FODMAP cooking.", None),
        ("Fish & seafood", "safe", "All fresh fish and seafood. Canned tuna/salmon in brine or oil also fine.", None),
        ("Eggs", "safe", "Any amount. Scrambled, poached, fried — eggs are completely FODMAP-free.", None),
        ("Tofu (firm)", "safe", "FODMAPs leach into liquid during processing. Firm tofu is a reliable source.", None),
        ("Tempeh", "safe", "Fermented soybeans — the fermentation reduces GOS significantly.", None),
        ("Canned lentils (rinsed)", "caution", "Up to 1/2 cup (46 g) rinsed well. Rinsing removes much of the GOS.", "Canned and rinsed is safer than home-cooked dried lentils."),
        ("Chickpeas (canned, rinsed)", "caution", "Up to 1/4 cup (42 g). GOS levels drop significantly with rinsing.", None),
        ("Legumes (dried, cooked)", "avoid", "Black beans, kidney beans, navy beans — all high in GOS.", None),
        ("Silken tofu", "avoid", "Softer tofu retains more FODMAPs from soaking liquid.", None),
        ("Processed meats with additives", "caution", "Many sausages, deli meats, burgers contain onion, garlic powder, HFCS. Always read labels.", "Plain meat only — make your own seasoning blends."),
    ],
    "Nuts & Seeds": [
        ("Macadamia nuts", "safe", "Up to 20 nuts (40 g). One of the best low-FODMAP nut choices.", None),
        ("Peanuts", "safe", "Up to 32 nuts (28 g). Peanut butter is also fine — choose varieties without added sugar.", None),
        ("Pecans", "safe", "Up to 10 halves (20 g). Great for baking.", None),
        ("Pine nuts", "safe", "Up to 1 tbsp (14 g).", None),
        ("Walnuts", "safe", "Up to 10 walnut halves (30 g). High in omega-3s.", None),
        ("Pumpkin seeds", "safe", "Up to 2 tbsp (23 g). Great on salads and oat porridge.", None),
        ("Sunflower seeds", "safe", "Up to 2 tbsp (24 g). Also fine as sunflower seed butter.", None),
        ("Sesame seeds / tahini", "safe", "Up to 1 tbsp sesame seeds or 2 tbsp tahini (30 g).", None),
        ("Chia seeds", "safe", "Up to 2 tbsp (24 g). Great in puddings and smoothies.", None),
        ("Almonds", "caution", "Up to 10 whole almonds (12 g). Higher amounts become moderate/high in GOS and fructans.", "Almond milk is safe, but whole almonds in quantity are not."),
        ("Hazelnuts", "caution", "Up to 10 hazelnuts (15 g) only. Higher amounts are high in fructans.", None),
        ("Cashews", "avoid", "High in GOS and fructans. Even small amounts (10 cashews) are moderate-high.", None),
        ("Pistachios", "avoid", "Very high in fructans and GOS. One of the worst nuts for IBS.", None),
    ],
    "Condiments & Flavours": [
        ("Garlic-infused oil", "safe", "FODMAPs are water-soluble and don't transfer into oil. A brilliant way to get garlic flavour safely.", None),
        ("Soy sauce / tamari", "safe", "Normal cooking amounts are fine. Tamari (gluten-free soy sauce) is also safe.", None),
        ("Fish sauce", "safe", "Normal culinary amounts. A staple in Southeast Asian low-FODMAP cooking.", None),
        ("Dijon mustard", "safe", "Normal serving amounts. Whole-grain mustard also typically fine.", None),
        ("Mayonnaise", "safe", "Standard mayo is low FODMAP. Check for added garlic or onion.", None),
        ("Maple syrup", "safe", "Up to 2 tbsp. One of the better sweetener options.", None),
        ("Tomato paste (pure)", "safe", "Up to 2 tbsp. Check for onion/garlic in commercial varieties.", None),
        ("Honey", "avoid", "High in excess fructose. Even small amounts can be problematic.", None),
        ("Agave syrup", "avoid", "Very high in fructose. Despite being 'natural', it's one of the worst sweeteners here.", None),
        ("High-fructose corn syrup (HFCS)", "avoid", "Found in many processed foods, sauces, and fizzy drinks. Very high in fructose.", None),
        ("Onion powder / garlic powder", "avoid", "Highly concentrated — sometimes worse than fresh onion and garlic. Check every label.", None),
        ("Relish / chutney / ketchup", "caution", "Often contain onion, garlic, or HFCS. Small amounts of plain ketchup may be okay.", "Always read the label."),
        ("Barbecue sauce", "caution", "Most commercial BBQ sauces contain onion, garlic, and HFCS. Make your own or choose certified low-FODMAP brands.", None),
        ("Worcestershire sauce", "caution", "Contains onion/garlic — use sparingly or find a low-FODMAP version.", None),
    ],
    "Drinks": [
        ("Water", "safe", "Plain, sparkling, or mineral — all fine.", None),
        ("Black coffee", "safe", "Brewed coffee is low FODMAP. Watch the milk addition.", None),
        ("Green tea / black tea", "safe", "Plain tea is fine.", None),
        ("Peppermint tea", "safe", "Actually beneficial for IBS symptoms. One of the best tea choices.", None),
        ("Sparkling water / soda water", "safe", "Fine without added sweeteners or flavours.", None),
        ("Spirits (gin, vodka, whisky)", "safe", "Undiluted spirits are low FODMAP. Use soda water as a mixer, not lemonade.", None),
        ("Wine (red or white)", "safe", "One standard glass (150 ml). Don't rely on this daily.", None),
        ("Orange juice (fresh)", "caution", "Up to 125 ml. Higher amounts become high in fructose.", "Eating the whole fruit is better than juicing."),
        ("Beer (regular)", "caution", "One small bottle (330 ml) is borderline. Gluten-free beer is a safer choice.", None),
        ("Apple juice", "avoid", "Very high in fructose. Often added to 'health' drinks and cereals.", None),
        ("Fruit juice (pear, mango — large amounts)", "avoid", "Concentrated fructose from high-FODMAP fruits.", None),
        ("Regular milky drinks (lattes, hot choc)", "avoid", "Contain lactose from dairy milk.", None),
    ],
    "Sweeteners": [
        ("White sugar (sucrose)", "safe", "Fructose and glucose in equal measure — balanced, so no excess fructose.", None),
        ("Glucose / dextrose", "safe", "Pure glucose contains no fructose at all.", None),
        ("Maple syrup", "safe", "Up to 2 tbsp — mostly sucrose.", None),
        ("Stevia (pure)", "safe", "A natural zero-calorie option. Check for added inulin/chicory in blended products.", None),
        ("Honey", "avoid", "High in excess fructose. Even a teaspoon can be enough to trigger.", None),
        ("Agave", "avoid", "Up to 90% fructose content. One of the worst choices.", None),
        ("High-fructose corn syrup", "avoid", "Hidden in fizzy drinks, sauces, cereals, and processed snacks.", None),
        ("Sorbitol (E420)", "avoid", "A polyol used as a sugar-free sweetener. Very high FODMAP.", None),
        ("Mannitol (E421)", "avoid", "Another polyol sweetener. Found in some medications and sugarless gum.", None),
        ("Xylitol (E967)", "avoid", "Common in sugar-free chewing gum and mints. A polyol.", None),
        ("Maltitol (E965)", "avoid", "Found in 'diabetic' and 'sugar-free' chocolates. High polyol content.", None),
        ("Fructose (added)", "avoid", "Pure fructose added to products. Excess fructose is a core FODMAP.", None),
        ("Inulin / chicory root", "avoid", "Added to many 'healthy' protein bars, yoghurts, and breads as a prebiotic. Very high fructan content.", None),
    ],
}

def badge_cell(status):
    if status == "safe":
        return Paragraph('<font color="#27500A">&#10003; Safe</font>', 
                         ParagraphStyle("b", fontSize=8, fontName="Helvetica-Bold", 
                                        backColor=GREEN_LIGHT, borderPadding=2, leading=10))
    elif status == "caution":
        return Paragraph('<font color="#633806">~ Caution</font>', 
                         ParagraphStyle("b", fontSize=8, fontName="Helvetica-Bold", 
                                        backColor=AMBER_LIGHT, borderPadding=2, leading=10))
    else:
        return Paragraph('<font color="#791F1F">&#10007; Avoid</font>', 
                         ParagraphStyle("b", fontSize=8, fontName="Helvetica-Bold", 
                                        backColor=RED_LIGHT, borderPadding=2, leading=10))

def name_style(status):
    if status == "safe": return food_name_safe
    if status == "caution": return food_name_caution
    return food_name_avoid

def left_color(status):
    if status == "safe": return GREEN_MID
    if status == "caution": return AMBER_MID
    return RED_MID

story = []

# Cover / Title block
story.append(Spacer(1, 0.3*inch))
story.append(Paragraph("Low-FODMAP Food Guide", title_style))
story.append(Paragraph("Complete reference — foods to eat, limit, and avoid", subtitle_style))
story.append(Spacer(1, 0.15*inch))
story.append(HRFlowable(width="100%", thickness=0.5, color=BORDER))
story.append(Spacer(1, 0.1*inch))

# Legend row
legend_data = [
    [
        Paragraph('<font color="#27500A"><b>&#10003; Safe</b></font> — generally fine at normal portions', legend_style),
        Paragraph('<font color="#633806"><b>~ Caution</b></font> — portion-dependent; see notes', legend_style),
        Paragraph('<font color="#791F1F"><b>&#10007; Avoid</b></font> — known FODMAP triggers', legend_style),
    ]
]
legend_table = Table(legend_data, colWidths=["33%", "34%", "33%"])
legend_table.setStyle(TableStyle([
    ("BACKGROUND", (0,0),(0,0), GREEN_LIGHT),
    ("BACKGROUND", (1,0),(1,0), AMBER_LIGHT),
    ("BACKGROUND", (2,0),(2,0), RED_LIGHT),
    ("TOPPADDING", (0,0),(-1,-1), 6),
    ("BOTTOMPADDING", (0,0),(-1,-1), 6),
    ("LEFTPADDING", (0,0),(-1,-1), 8),
    ("RIGHTPADDING", (0,0),(-1,-1), 8),
    ("ROUNDEDCORNERS", [4]),
]))
story.append(legend_table)
story.append(Spacer(1, 0.15*inch))

# Key tips note
tips = [
    "Portion size is critical — many 'caution' foods are safe below a threshold.",
    "Onion and garlic are hidden in most processed foods — always read labels. Use garlic-infused oil as a safe substitute.",
    "'Sugar-free' products often contain polyols (sorbitol, xylitol, mannitol) — all high FODMAP.",
    "Inulin/chicory root is added to many 'healthy' bars and yoghurts as a prebiotic — it is very high in fructans.",
    "Canned legumes, rinsed well, are significantly lower in FODMAPs than home-cooked dried legumes.",
]
tip_block = Table(
    [[Paragraph("Key tips", ParagraphStyle("kh", fontSize=10, fontName="Helvetica-Bold", textColor=BLACK, leading=14)),
      Paragraph("&nbsp;", detail_style)]] +
    [[Paragraph(f"• {t}", note_style), Paragraph("&nbsp;", detail_style)] for t in tips],
    colWidths=["97%", "3%"]
)
tip_block.setStyle(TableStyle([
    ("BACKGROUND", (0,0),(-1,-1), GRAY_BG),
    ("TOPPADDING", (0,0),(-1,-1), 4),
    ("BOTTOMPADDING", (0,0),(-1,-1), 2),
    ("LEFTPADDING", (0,0),(-1,-1), 10),
    ("RIGHTPADDING", (0,0),(-1,-1), 4),
]))
story.append(tip_block)
story.append(Spacer(1, 0.2*inch))
story.append(HRFlowable(width="100%", thickness=0.5, color=BORDER))

# Categories
page_w = letter[0] - 1.4*inch

for cat, foods in data.items():
    story.append(Spacer(1, 0.1*inch))
    story.append(Paragraph(cat, cat_style))

    # Build table rows
    rows = []
    for (name, status, detail, tip) in foods:
        detail_text = detail
        if tip:
            detail_text = detail + f" <i>{tip}</i>"
        name_cell = [Paragraph(name, name_style(status))]
        detail_cell = Paragraph(detail_text, detail_style)
        badge = badge_cell(status)
        rows.append([name_cell + [detail_cell], badge])

    # Two-column layout: name+detail | badge
    col_widths = [page_w * 0.82, page_w * 0.18]
    tbl = Table(rows, colWidths=col_widths, repeatRows=0)
    
    # Build style
    ts = [
        ("TOPPADDING",    (0,0),(-1,-1), 5),
        ("BOTTOMPADDING", (0,0),(-1,-1), 5),
        ("LEFTPADDING",   (0,0),(-1,-1), 8),
        ("RIGHTPADDING",  (0,0),(-1,-1), 4),
        ("VALIGN",        (0,0),(-1,-1), "TOP"),
        ("ALIGN",         (1,0),(1,-1), "CENTER"),
        ("LINEBELOW",     (0,0),(-1,-2), 0.3, BORDER),
    ]
    for i, (_, status, _, _) in enumerate(foods):
        bg = GREEN_LIGHT if status == "safe" else (AMBER_LIGHT if status == "caution" else RED_LIGHT)
        lc = left_color(status)
        ts.append(("BACKGROUND", (0,i),(0,i), bg))
        ts.append(("LINEBELOW",  (0,i),(0,i), 0.3, BORDER))
        ts.append(("LINEBEFORE", (0,i),(0,i), 3, lc))
    
    tbl.setStyle(TableStyle(ts))
    story.append(KeepTogether([tbl]))
    story.append(Spacer(1, 0.05*inch))

# Footer note
story.append(Spacer(1, 0.2*inch))
story.append(HRFlowable(width="100%", thickness=0.5, color=BORDER))
story.append(Spacer(1, 0.1*inch))
story.append(Paragraph(
    "This guide is for informational purposes only. Always consult your healthcare provider or a registered dietitian "
    "before starting a FODMAP elimination diet. The Monash University FODMAP App provides the most up-to-date, "
    "research-backed portion data.",
    ParagraphStyle("footer", fontSize=8, fontName="Helvetica", textColor=GRAY_TEXT, leading=11, alignment=TA_CENTER)
))

doc.build(story)
print("Done:", OUTPUT)

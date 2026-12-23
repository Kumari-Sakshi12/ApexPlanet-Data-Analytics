import os
import pandas as pd
import matplotlib.pyplot as plt
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor

# Project folders
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FIGURES_DIR = os.path.join(BASE_DIR, "figures")
RESULTS_DIR = os.path.join(BASE_DIR, "sql", "results")

# Create PowerPoint presentation
prs = Presentation()
prs.slide_width = Inches(13.33)
prs.slide_height = Inches(7.5)

# Colors
DARK_BLUE = RGBColor(31, 55, 85)
WHITE = RGBColor(255, 255, 255)
LIGHT_BLUE = RGBColor(220, 235, 247)

def add_title(slide, title):
    box = slide.shapes.add_textbox(
        Inches(0.5), Inches(0.2), Inches(12), Inches(0.6)
    )
    paragraph = box.text_frame.paragraphs[0]
    paragraph.text = title
    paragraph.font.size = Pt(26)
    paragraph.font.bold = True
    paragraph.font.color.rgb = DARK_BLUE

def add_text(slide, text, x, y, w, h, size=16, bold=False):
    box = slide.shapes.add_textbox(
        Inches(x), Inches(y), Inches(w), Inches(h)
    )
    paragraph = box.text_frame.paragraphs[0]
    paragraph.text = str(text)
    paragraph.font.size = Pt(size)
    paragraph.font.bold = bold
    paragraph.font.color.rgb = DARK_BLUE

def add_chart(slide, filename, x, y, w, h):
    path = os.path.join(FIGURES_DIR, filename)
    if os.path.exists(path):
        slide.shapes.add_picture(
            path, Inches(x), Inches(y), width=Inches(w), height=Inches(h)
        )
    else:
        add_text(slide, f"Chart not found: {filename}", x, y, w, h, 12)

# Read dataset
csv_path = os.path.join(BASE_DIR, "data", "cleaned_sales_data.csv")
df = pd.read_csv(csv_path)

# Calculate KPIs
total_sales = df["Total_Sales"].sum()
total_orders = df["Order_ID"].nunique()
total_customers = df["Customer_ID"].nunique()
total_quantity = df["Quantity"].sum()

# Slide 1: Title
slide = prs.slides.add_slide(prs.slide_layouts[6])
slide.background.fill.solid()
slide.background.fill.fore_color.rgb = LIGHT_BLUE

add_text(slide, "SALES DATA ANALYTICS", 1, 1.5, 11, 1, 32, True)
add_text(slide, "Business Intelligence Dashboard Mockup", 1, 2.5, 11, 0.6, 22)
add_text(slide, "Task 2 | Sales Performance Analysis", 1, 3.4, 11, 0.5, 18)

# Slide 2: KPI Dashboard
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_title(slide, "Sales Performance Overview")

kpis = [
    ("Total Sales", f"Rs. {total_sales:,.2f}"),
    ("Total Orders", f"{total_orders:,}"),
    ("Total Customers", f"{total_customers:,}"),
    ("Units Sold", f"{total_quantity:,}")
]

positions = [(0.7, 1.4), (6.8, 1.4), (0.7, 3.2), (6.8, 3.2)]

for (label, value), (x, y) in zip(kpis, positions):
    shape = slide.shapes.add_shape(
        1, Inches(x), Inches(y), Inches(5.5), Inches(1.3)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = LIGHT_BLUE
    shape.line.color.rgb = DARK_BLUE

    add_text(slide, label, x + 0.2, y + 0.15, 5, 0.35, 16, True)
    add_text(slide, value, x + 0.2, y + 0.6, 5, 0.5, 22, True)

# Slide 3: Category and City Analysis
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_title(slide, "Category and City-wise Sales Analysis")
add_chart(slide, "category_sales.png", 0.5, 1.1, 6.0, 5.5)
add_chart(slide, "city_sales.png", 6.8, 1.1, 6.0, 5.5)

# Slide 4: Monthly and Gender Analysis
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_title(slide, "Monthly Sales and Gender Analysis")
add_chart(slide, "monthly_sales.png", 0.5, 1.1, 6.0, 5.5)
add_chart(slide, "gender_sales.png", 6.8, 1.1, 6.0, 5.5)

# Slide 5: Product and Customer Analysis
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_title(slide, "Product and Customer Analysis")
add_chart(slide, "top_products.png", 0.5, 1.1, 6.0, 5.5)
add_chart(slide, "age_distribution.png", 6.8, 1.1, 6.0, 5.5)

# Slide 6: Key Business Insights
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_title(slide, "Key Business Insights")

insights = [
    "1. Analyze category-wise sales to identify top-performing categories.",
    "2. Compare city-wise sales to understand regional performance.",
    "3. Study monthly sales trends to identify growth patterns.",
    "4. Evaluate product performance to support inventory decisions.",
    "5. Use customer demographics to understand purchasing behavior."
]

for i, insight in enumerate(insights):
    add_text(slide, insight, 0.8, 1.3 + i * 0.9, 11.5, 0.6, 17)

# Save presentation
output_path = os.path.join(BASE_DIR, "dashboard_mockup.pptx")
prs.save(output_path)

print("Dashboard created successfully!")
print("Saved at:", output_path)
print("Total slides:", len(prs.slides))
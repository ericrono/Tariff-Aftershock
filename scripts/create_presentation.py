"""
Create PowerPoint Presentation for Yale Budget Lab Tariff Analysis
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
import os

def create_presentation():
    """Create a comprehensive PowerPoint presentation"""
    
    # Create presentation object
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)
    
    # Define color scheme
    TITLE_COLOR = RGBColor(46, 134, 171)  # Blue
    ACCENT_COLOR = RGBColor(214, 34, 70)  # Red
    
    # Slide 1: Title Slide
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank layout
    
    # Add title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(2), Inches(9), Inches(1))
    title_frame = title_box.text_frame
    title_frame.text = "Yale Budget Lab Tariff Analysis"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(54)
    title_para.font.bold = True
    title_para.font.color.rgb = TITLE_COLOR
    title_para.alignment = PP_ALIGN.CENTER
    
    # Add subtitle
    subtitle_box = slide.shapes.add_textbox(Inches(0.5), Inches(3.2), Inches(9), Inches(0.6))
    subtitle_frame = subtitle_box.text_frame
    subtitle_frame.text = "State of U.S. Tariffs: February 20, 2026 Update"
    subtitle_para = subtitle_frame.paragraphs[0]
    subtitle_para.font.size = Pt(28)
    subtitle_para.alignment = PP_ALIGN.CENTER
    
    # Add author info
    author_box = slide.shapes.add_textbox(Inches(0.5), Inches(6.5), Inches(9), Inches(0.5))
    author_frame = author_box.text_frame
    author_frame.text = "Comprehensive Economic Impact Analysis"
    author_para = author_frame.paragraphs[0]
    author_para.font.size = Pt(18)
    author_para.alignment = PP_ALIGN.CENTER
    author_para.font.italic = True
    
    # Slide 2: Executive Summary
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Executive Summary"
    title.text_frame.paragraphs[0].font.color.rgb = TITLE_COLOR
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "Key Findings"
    
    p = tf.add_paragraph()
    p.text = "💰 $927 Billion revenue over 10 years (dynamic scoring)"
    p.level = 0
    
    p = tf.add_paragraph()
    p.text = "📉 -0.1% long-run GDP decline"
    p.level = 0
    
    p = tf.add_paragraph()
    p.text = "🏠 $618 average household income loss"
    p.level = 0
    
    p = tf.add_paragraph()
    p.text = "🏭 Manufacturing wins (+2.6%), Agriculture loses (-1.4%)"
    p.level = 0
    
    p = tf.add_paragraph()
    p.text = "🌍 Trade wars have no winners - all major economies affected"
    p.level = 0
    
    # Slide 3: Tariff Rate Evolution
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Tariff Rate Evolution"
    title.text_frame.paragraphs[0].font.color.rgb = TITLE_COLOR
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "Historical Context (2015-2025)"
    
    p = tf.add_paragraph()
    p.text = "2015-2017: Stable at ~1.5% (pre-trade war era)"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "2018: First jump to 1.89% (initial tariffs)"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "2019-2024: Gradual increase to 2.42%"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "2025: Massive jump to 8.0% (230% increase!)"
    p.level = 1
    p.font.bold = True
    p.font.color.rgb = ACCENT_COLOR
    
    p = tf.add_paragraph()
    p.text = ""
    
    p = tf.add_paragraph()
    p.text = "Post-Substitution Effect"
    p.level = 0
    
    p = tf.add_paragraph()
    p.text = "Consumers adapt and switch to alternatives"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "Effective rate: 8.0% (down from 9.1% pre-substitution)"
    p.level = 1
    
    # Slide 4: Add Historical Tariffs Chart
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.6))
    title_frame = title_box.text_frame
    title_frame.text = "Historical Tariff Rates (2015-2025)"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(32)
    title_para.font.bold = True
    title_para.font.color.rgb = TITLE_COLOR
    
    # Add image
    img_path = 'outputs/visualizations/fig1_historical_tariffs.png'
    if os.path.exists(img_path):
        slide.shapes.add_picture(img_path, Inches(0.5), Inches(1.2), width=Inches(9))
    
    # Slide 5: Revenue Projections
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Revenue Projections: $927B Over 10 Years"
    title.text_frame.paragraphs[0].font.color.rgb = TITLE_COLOR
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "Dynamic vs Conventional Scoring"
    
    p = tf.add_paragraph()
    p.text = "Conventional Scoring: $1.14 Trillion"
    p.level = 1
    p.text = "Static analysis, no behavioral changes"
    p.level = 2
    
    p = tf.add_paragraph()
    p.text = "Dynamic Scoring: $927 Billion (more realistic)"
    p.level = 1
    p.font.bold = True
    
    p = tf.add_paragraph()
    p.text = "Accounts for GDP decline and substitution effects"
    p.level = 2
    
    p = tf.add_paragraph()
    p.text = "$213B gap shows importance of realistic modeling"
    p.level = 2
    
    p = tf.add_paragraph()
    p.text = ""
    
    p = tf.add_paragraph()
    p.text = "Key Metrics"
    p.level = 0
    
    p = tf.add_paragraph()
    p.text = "Average annual revenue: $92.7B"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "Annual growth rate: $11.2B/year"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "2036 forecast: $154.2B (ML projection)"
    p.level = 1
    
    # Slide 6: Revenue Chart
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.6))
    title_frame = title_box.text_frame
    title_frame.text = "Revenue Projections with ML Forecast to 2040"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(32)
    title_para.font.bold = True
    title_para.font.color.rgb = TITLE_COLOR
    
    img_path = 'outputs/visualizations/fig2_revenue_projections.png'
    if os.path.exists(img_path):
        slide.shapes.add_picture(img_path, Inches(0.5), Inches(1.2), width=Inches(9))
    
    # Slide 7: Economic Impact
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Economic Impact on American Families"
    title.text_frame.paragraphs[0].font.color.rgb = TITLE_COLOR
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "Macroeconomic Effects"
    
    p = tf.add_paragraph()
    p.text = "Long-Run GDP: -0.1% (permanent decline)"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "Equivalent to $25B annual loss"
    p.level = 2
    
    p = tf.add_paragraph()
    p.text = "Household Income Loss: $618 per family"
    p.level = 1
    p.font.color.rgb = ACCENT_COLOR
    
    p = tf.add_paragraph()
    p.text = "1.2% of median household income"
    p.level = 2
    
    p = tf.add_paragraph()
    p.text = "Unemployment: +0.3 percentage points"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "~500,000 jobs affected"
    p.level = 2
    
    p = tf.add_paragraph()
    p.text = "Price Level: +0.5% (inflationary pressure)"
    p.level = 1
    
    # Slide 8: Sectoral Winners and Losers
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Sectoral Winners and Losers"
    title.text_frame.paragraphs[0].font.color.rgb = TITLE_COLOR
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "Winners (2 sectors)"
    tf.paragraphs[0].font.color.rgb = RGBColor(6, 167, 125)  # Green
    
    p = tf.add_paragraph()
    p.text = "Durable Goods Manufacturing: +2.6%"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "Total Manufacturing: +1.2%"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = ""
    
    p = tf.add_paragraph()
    p.text = "Losers (13 sectors)"
    p.level = 0
    p.font.color.rgb = ACCENT_COLOR
    
    p = tf.add_paragraph()
    p.text = "Agriculture: -1.4%"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "Mining: -1.1%"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "Non-Durable Goods: -0.8%"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "Services sectors: -0.1% to -0.5%"
    p.level = 1
    
    # Slide 9: Sectoral GDP Chart
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.6))
    title_frame = title_box.text_frame
    title_frame.text = "Long-Run GDP Changes by Sector"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(32)
    title_para.font.bold = True
    title_para.font.color.rgb = TITLE_COLOR
    
    img_path = 'outputs/visualizations/fig3_sectoral_gdp.png'
    if os.path.exists(img_path):
        slide.shapes.add_picture(img_path, Inches(0.5), Inches(1.2), width=Inches(9))
    
    # Slide 10: Regional Impact
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Regional Tariff Distribution"
    title.text_frame.paragraphs[0].font.color.rgb = TITLE_COLOR
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "Geographic Burden (Post-Substitution)"
    
    p = tf.add_paragraph()
    p.text = "Mexico: 9.2% (highest burden)"
    p.level = 1
    p.font.color.rgb = ACCENT_COLOR
    
    p = tf.add_paragraph()
    p.text = "Integrated supply chains most affected"
    p.level = 2
    
    p = tf.add_paragraph()
    p.text = "China: 6.8%"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "Largest substitution effect (-1.5 pp)"
    p.level = 2
    
    p = tf.add_paragraph()
    p.text = "Canada: 4.1% (lowest burden)"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "Energy and raw materials less affected"
    p.level = 2
    
    p = tf.add_paragraph()
    p.text = ""
    
    p = tf.add_paragraph()
    p.text = "Average substitution effect: 1.26 pp"
    p.level = 0
    
    # Slide 11: Regional Chart
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.6))
    title_frame = title_box.text_frame
    title_frame.text = "Regional Tariff Comparison"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(32)
    title_para.font.bold = True
    title_para.font.color.rgb = TITLE_COLOR
    
    img_path = 'outputs/visualizations/fig4_regional_tariffs.png'
    if os.path.exists(img_path):
        slide.shapes.add_picture(img_path, Inches(0.5), Inches(1.2), width=Inches(9))
    
    # Slide 12: Commodity Prices
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.6))
    title_frame = title_box.text_frame
    title_frame.text = "Commodity Price Effects"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(32)
    title_para.font.bold = True
    title_para.font.color.rgb = TITLE_COLOR
    
    img_path = 'outputs/visualizations/fig5_commodity_prices.png'
    if os.path.exists(img_path):
        slide.shapes.add_picture(img_path, Inches(0.5), Inches(1.2), width=Inches(9))
    
    # Slide 13: International Impact
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.6))
    title_frame = title_box.text_frame
    title_frame.text = "International GDP Impacts"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(32)
    title_para.font.bold = True
    title_para.font.color.rgb = TITLE_COLOR
    
    img_path = 'outputs/visualizations/fig6_country_gdp.png'
    if os.path.exists(img_path):
        slide.shapes.add_picture(img_path, Inches(0.5), Inches(1.2), width=Inches(9))
    
    # Slide 14: Key Insights
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Key Insights"
    title.text_frame.paragraphs[0].font.color.rgb = TITLE_COLOR
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "What We Learned"
    
    p = tf.add_paragraph()
    p.text = "Dynamic scoring is essential"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "Conventional scoring overestimates by $213B"
    p.level = 2
    
    p = tf.add_paragraph()
    p.text = "Price effects are permanent"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "Correlation r=0.9999 between short and long-run"
    p.level = 2
    
    p = tf.add_paragraph()
    p.text = "Concentrated benefits, diffuse costs"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "2 winning sectors vs 13 losing sectors"
    p.level = 2
    
    p = tf.add_paragraph()
    p.text = "Trade wars have no winners"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "Even the U.S. experiences GDP decline"
    p.level = 2
    
    # Slide 15: Methodology
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Methodology"
    title.text_frame.paragraphs[0].font.color.rgb = TITLE_COLOR
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "Analytical Approach"
    
    p = tf.add_paragraph()
    p.text = "Data Source: Yale Budget Lab Report"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "7 comprehensive datasets analyzed"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "Statistical Methods"
    p.level = 0
    
    p = tf.add_paragraph()
    p.text = "Descriptive statistics and correlation analysis"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "Linear regression for revenue forecasting (R²=0.71)"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "Dynamic scoring with behavioral adjustments"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "Outputs"
    p.level = 0
    
    p = tf.add_paragraph()
    p.text = "8 publication-quality visualizations (300 DPI)"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "7 CSV data exports for further analysis"
    p.level = 1
    
    # Slide 16: Conclusions
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    title = slide.shapes.title
    title.text = "Conclusions"
    title.text_frame.paragraphs[0].font.color.rgb = TITLE_COLOR
    
    content = slide.placeholders[1]
    tf = content.text_frame
    tf.text = "The Trade-Off"
    
    p = tf.add_paragraph()
    p.text = "What Tariffs Achieve ✓"
    p.level = 0
    p.font.color.rgb = RGBColor(6, 167, 125)
    
    p = tf.add_paragraph()
    p.text = "$927B revenue over 10 years"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "Manufacturing protection (+2.6% GDP)"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = ""
    
    p = tf.add_paragraph()
    p.text = "What Tariffs Cost ✗"
    p.level = 0
    p.font.color.rgb = ACCENT_COLOR
    
    p = tf.add_paragraph()
    p.text = "-0.1% permanent GDP loss ($25B/year)"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "$618 household burden"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "500K jobs affected"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "Agriculture and services sectors decline"
    p.level = 1
    
    # Slide 17: Thank You
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(2.5), Inches(9), Inches(1))
    title_frame = title_box.text_frame
    title_frame.text = "Thank You"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(54)
    title_para.font.bold = True
    title_para.font.color.rgb = TITLE_COLOR
    title_para.alignment = PP_ALIGN.CENTER
    
    subtitle_box = slide.shapes.add_textbox(Inches(0.5), Inches(4), Inches(9), Inches(1))
    subtitle_frame = subtitle_box.text_frame
    subtitle_frame.text = "Questions?"
    subtitle_para = subtitle_frame.paragraphs[0]
    subtitle_para.font.size = Pt(36)
    subtitle_para.alignment = PP_ALIGN.CENTER
    
    contact_box = slide.shapes.add_textbox(Inches(0.5), Inches(6), Inches(9), Inches(0.8))
    contact_frame = contact_box.text_frame
    contact_frame.text = "Data Source: Yale Budget Lab\nGitHub: github.com/ericrono/Tariff-Aftershock"
    contact_para = contact_frame.paragraphs[0]
    contact_para.font.size = Pt(14)
    contact_para.alignment = PP_ALIGN.CENTER
    
    # Save presentation
    output_path = 'outputs/Yale_Tariff_Analysis_Presentation.pptx'
    prs.save(output_path)
    print(f"✓ Presentation created: {output_path}")
    print(f"✓ Total slides: {len(prs.slides)}")
    return output_path

if __name__ == "__main__":
    print("Creating PowerPoint presentation...")
    print("="*60)
    
    try:
        output_file = create_presentation()
        print("="*60)
        print("SUCCESS! Presentation ready to use.")
        print(f"\nOpen: {output_file}")
    except Exception as e:
        print(f"ERROR: {e}")
        print("\nMake sure python-pptx is installed:")
        print("pip install python-pptx")

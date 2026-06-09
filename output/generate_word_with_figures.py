#!/usr/bin/env python3
"""
Generate Word document with images from manuscript_final.tex
Improved version with better formatting
"""

import re
import os
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn

def clean_latex(text):
    """Clean LaTeX formatting from text"""
    # Remove label commands
    text = re.sub(r'\\label\{[^}]+\}', '', text)

    # Remove begin/end commands
    text = re.sub(r'\\begin\{[^}]+\}', '', text)
    text = re.sub(r'\\end\{[^}]+\}', '', text)

    # Handle text formatting
    text = re.sub(r'\\textbf\{([^}]+)\}', r'\1', text)
    text = re.sub(r'\\textit\{([^}]+)\}', r'\1', text)
    text = re.sub(r'\\emph\{([^}]+)\}', r'\1', text)

    # Remove section commands (we'll handle these separately)
    text = re.sub(r'\\section\{([^}]+)\}', r'\1', text)
    text = re.sub(r'\\subsection\{([^}]+)\}', r'\1', text)
    text = re.sub(r'\\subsubsection\{([^}]+)\}', r'\1', text)

    # Remove other formatting
    text = re.sub(r'\\centerline\{([^}]+)\}', r'\1', text)
    text = re.sub(r'\\newline', '\n', text)
    text = re.sub(r'\\item', '• ', text)

    # Handle math mode
    text = re.sub(r'\$([^$]+)\$', r'\1', text)
    text = re.sub(r'\\frac\{([^}]+)\}\{([^}]+)\}', r'(\1)/(\2)', text)
    text = re.sub(r'\\sum\{[^}]*\}', '∑', text)
    text = re.sub(r'\\mathbb\{([^}]+)\}', r'\1', text)
    text = re.sub(r'\\boldsymbol\{([^}]+)\}', r'\1', text)

    # Handle Greek letters
    greek_letters = {
        '\\partial': '∂', '\\Delta': 'Δ', '\\sigma': 'σ', '\\rho': 'ρ',
        '\\lambda': 'λ', '\\gamma': 'γ', '\\phi': 'φ', '\\Gamma': 'Γ',
        '\\alpha': 'α', '\\beta': 'β', '\\epsilon': 'ε', '\\theta': 'θ'
    }
    for latex, symbol in greek_letters.items():
        text = text.replace(latex, symbol)

    # Handle other math symbols
    text = re.sub(r'\\infty', '∞', text)
    text = re.sub(r'\\approx', '≈', text)
    text = re.sub(r'\\geq', '≥', text)
    text = re.sub(r'\\leq', '≤', text)
    text = re.sub(r'\\neq', '≠', text)
    text = re.sub(r'\\rightarrow', '→', text)
    text = re.sub(r'\\Rightarrow', '⇒', text)
    text = re.sub(r'\\quad', '  ', text)
    text = re.sub(r'\\qquad', '    ', text)
    text = re.sub(r'\\[,;]', ' ', text)

    # Handle special characters
    text = re.sub(r'\\&', '&', text)
    text = re.sub(r'\\%', '%', text)
    text = re.sub(r'\\_', '_', text)
    text = re.sub(r'\\textless', '<', text)
    text = re.sub(r'\\textgreater', '>', text)
    text = re.sub(r'``', '"', text)
    text = re.sub(r"''", '"', text)
    text = re.sub(r'---', '—', text)
    text = re.sub(r'--', '–', text)

    # Remove cite commands
    text = re.sub(r'\\cite\{[^}]+\}', '', text)

    # Remove remaining braces (but keep content)
    text = re.sub(r'\{([^}]*)\}', r'\1', text)

    # Remove remaining LaTeX commands
    text = re.sub(r'\\[a-zA-Z]+\*?', '', text)

    # Clean up extra whitespace
    text = re.sub(r'\n\s*\n\s*\n', '\n\n', text)
    text = re.sub(r'^\s+', '', text, flags=re.MULTILINE)
    text = text.strip()

    return text

def add_figure(doc, figure_num, figures_dir):
    """Add a figure to the document"""
    figure_map = {
        1: 'figure1_promotion_tournament.png',
        2: 'figure2_land_finance.png',
        3: 'figure3_institutional_constraints.png',
        4: 'figure4_temporal_heterogeneity.png',
        5: 'figure5_regional_heterogeneity.png',
        6: 'figure6_model_comparison.png',
        7: 'figure7_shap_summary.png',
        8: 'figure8_partial_dependence.png',
        9: 'figure9_counterfactual.png',
        10: 'figure10_shap_interaction.png'
    }

    if figure_num in figure_map:
        figure_path = os.path.join(figures_dir, figure_map[figure_num])
        if os.path.exists(figure_path):
            # Add figure caption
            caption = doc.add_paragraph()
            caption.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run = caption.add_run(f'Figure {figure_num}')
            run.bold = True
            run.font.size = Pt(11)

            # Add the image
            para = doc.add_paragraph()
            para.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run = para.add_run()
            run.add_picture(figure_path, width=Inches(6))

            # Add spacing after figure
            doc.add_paragraph()
            return True
    return False

def process_tex_to_word(tex_path, output_path, figures_dir):
    """Convert tex file to Word document with images"""

    # Create document
    doc = Document()

    # Set document properties
    core_properties = doc.core_properties
    core_properties.author = 'Academic Research'
    core_properties.title = 'Government Intervention Variables in County-Level Bidding Prediction'

    # Read tex file
    with open(tex_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Split content into blocks (paragraphs)
    blocks = content.split('\n\n')

    for block in blocks:
        block = block.strip()

        # Skip empty blocks
        if not block:
            continue

        # Handle section headers
        if block.startswith('\\section{'):
            match = re.search(r'\\section\{([^}]+)\}', block)
            if match:
                title = clean_latex(match.group(1))
                if title:
                    heading = doc.add_heading(title, level=1)

        elif block.startswith('\\subsection{'):
            match = re.search(r'\\subsection\{([^}]+)\}', block)
            if match:
                title = clean_latex(match.group(1))
                if title:
                    heading = doc.add_heading(title, level=2)

        elif block.startswith('\\subsubsection{'):
            match = re.search(r'\\subsubsection\{([^}]+)\}', block)
            if match:
                title = clean_latex(match.group(1))
                if title:
                    heading = doc.add_heading(title, level=3)

        # Handle figure placeholders
        elif '[Figure' in block and 'about here' in block:
            figure_nums = re.findall(r'Figure (\d+)', block)
            for fig_num in figure_nums:
                add_figure(doc, int(fig_num), figures_dir)

        # Handle table placeholders
        elif '[Table' in block and 'about here' in block:
            table_nums = re.findall(r'Table (\d+)', block)
            for table_num in table_nums:
                para = doc.add_paragraph()
                para.alignment = WD_ALIGN_PARAGRAPH.CENTER
                run = para.add_run(f'[Table {table_num} - See manuscript for details]')
                run.italic = True

        # Handle horizontal rules
        elif 'begin{center}\\rule' in block:
            doc.add_paragraph('─' * 50)

        # Skip LaTeX table environments
        elif block.startswith('\\begin{table}'):
            continue
        elif block.startswith('\\begin{tabular}'):
            continue

        # Handle regular text
        else:
            # Skip pure LaTeX commands
            lines = block.split('\n')
            clean_lines = []

            for line in lines:
                line = line.strip()

                # Skip lines that are only LaTeX commands
                if line.startswith('\\') and not line.startswith('\\text'):
                    continue

                # Skip lines with only formatting
                if line in ['}', '{', '\\end{table}', '\\end{tabular}']:
                    continue

                # Clean the line
                cleaned = clean_latex(line)

                if cleaned:
                    clean_lines.append(cleaned)

            # Join and add to document
            text = ' '.join(clean_lines)

            if text and len(text) > 1:
                # Check if it's a bold text line
                if block.strip().startswith('\\textbf{'):
                    para = doc.add_paragraph()
                    run = para.add_run(text)
                    run.bold = True
                else:
                    doc.add_paragraph(text)

    # Save document
    doc.save(output_path)
    print(f"Word document saved to: {output_path}")
    print(f"Document includes {len([f for f in os.listdir(figures_dir) if f.endswith('.png')])} figures")

def main():
    # Paths
    tex_path = r'C:\Users\LENOVO\papers\ce_county_bidding\output\manuscript_final.tex'
    output_path = r'C:\Users\LENOVO\papers\ce_county_bidding\output\manuscript_with_figures.docx'
    figures_dir = r'C:\Users\LENOVO\papers\ce_county_bidding\output\figures'

    # Check if files exist
    if not os.path.exists(tex_path):
        print(f"Error: TEX file not found: {tex_path}")
        return

    if not os.path.exists(figures_dir):
        print(f"Error: Figures directory not found: {figures_dir}")
        return

    # Process
    process_tex_to_word(tex_path, output_path, figures_dir)

if __name__ == '__main__':
    main()

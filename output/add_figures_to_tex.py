#!/usr/bin/env python3
"""
Add figure references to TEX file and convert to Word
"""

import re
import os
import subprocess

def add_figure_references_to_tex(input_tex, output_tex, figures_dir):
    """Replace figure placeholders with actual figure references"""

    # Read the TEX file
    with open(input_tex, 'r', encoding='utf-8') as f:
        content = f.read()

    # Add preamble if not present
    if '\\usepackage{graphicx}' not in content:
        # Add preamble at the beginning
        preamble = """\\documentclass{article}
\\usepackage{graphicx}
\\usepackage{float}
\\usepackage[utf8]{inputenc}
\\usepackage{geometry}
\\geometry{a4paper, margin=1in}

\\begin{document}

"""
        content = preamble + content + "\n\\end{document}"

    # Map figure numbers to filenames
    figure_map = {
        '1': 'figure1_promotion_tournament.png',
        '2': 'figure2_land_finance.png',
        '3': 'figure3_institutional_constraints.png',
        '4': 'figure4_temporal_heterogeneity.png',
        '5': 'figure5_regional_heterogeneity.png',
        '6': 'figure6_model_comparison.png',
        '7': 'figure7_shap_summary.png',
        '8': 'figure8_partial_dependence.png',
        '9': 'figure9_counterfactual.png',
        '10': 'figure10_shap_interaction.png'
    }

    # Replace figure placeholders
    for fig_num, fig_file in figure_map.items():
        # Pattern: {[}Figure X about here{]}
        old_text = '{[}Figure ' + fig_num + ' about here{]}'

        # New LaTeX figure environment
        new_text = f"""
\\begin{{figure}}[H]
\\centering
\\includegraphics[width=0.9\\textwidth]{{figures/{fig_file}}}
\\caption{{Figure {fig_num}}}
\\end{{figure}}
"""

        content = content.replace(old_text, new_text)

    # Write the modified TEX file
    with open(output_tex, 'w', encoding='utf-8') as f:
        f.write(content)

    print(f"Modified TEX file saved to: {output_tex}")

    # Verify figures exist
    print("\nVerifying figures:")
    for fig_num, fig_file in figure_map.items():
        fig_path = os.path.join(figures_dir, fig_file)
        if os.path.exists(fig_path):
            print(f"  [OK] Figure {fig_num}: {fig_file}")
        else:
            print(f"  [MISSING] Figure {fig_num}: {fig_file} NOT FOUND")

def convert_to_word(tex_file, output_docx):
    """Convert TEX to DOCX using pandoc"""

    cmd = [
        'pandoc',
        tex_file,
        '-o', output_docx,
        '--resource-path=.'
    ]

    print(f"\nConverting to Word: {' '.join(cmd)}")
    result = subprocess.run(cmd, capture_output=True, text=True)

    if result.returncode == 0:
        print(f"[OK] Word document saved to: {output_docx}")
    else:
        print(f"[ERROR] Error converting to Word:")
        print(result.stderr)

def main():
    # Paths
    input_tex = r'C:\Users\LENOVO\papers\ce_county_bidding\output\manuscript_final.tex'
    output_tex = r'C:\Users\LENOVO\papers\ce_county_bidding\output\manuscript_with_figures.tex'
    output_docx = r'C:\Users\LENOVO\papers\ce_county_bidding\output\manuscript_with_figures.docx'
    figures_dir = r'C:\Users\LENOVO\papers\ce_county_bidding\output\figures'

    # Step 1: Add figure references
    add_figure_references_to_tex(input_tex, output_tex, figures_dir)

    # Step 2: Convert to Word
    convert_to_word(output_tex, output_docx)

    # Check file size
    if os.path.exists(output_docx):
        size_kb = os.path.getsize(output_docx) / 1024
        print(f"\nFinal document size: {size_kb:.1f} KB")

if __name__ == '__main__':
    main()

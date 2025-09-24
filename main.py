# -*- coding: utf-8 -*-
# Este archivo es para probar tu código localmente

import medical_data_visualizer

# Test your function by calling it here
print("Testing Medical Data Visualizer...")

try:
    # Test categorical plot
    print("Creating categorical plot...")
    medical_data_visualizer.draw_cat_plot()
    print("✅ Categorical plot created successfully!")
    
    # Test heat map
    print("Creating heat map...")
    medical_data_visualizer.draw_heat_map()
    print("✅ Heat map created successfully!")
    
    print("\n🎉 All visualizations created successfully!")
    print("Check the generated files:")
    print("- catplot.png (Categorical Plot)")
    print("- heatmap.png (Heat Map)")
    
except Exception as e:
    print(f"❌ Error: {e}")

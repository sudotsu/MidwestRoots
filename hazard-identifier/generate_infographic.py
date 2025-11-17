import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend for headless environments
import matplotlib.pyplot as plt
import matplotlib.patches as patches

# Set up the figure and axis for an A4/Letter sized flyer
fig, ax = plt.subplots(figsize=(8.5, 11))
ax.set_xlim(0, 8.5)
ax.set_ylim(0, 11)
ax.axis('off')

# --- COLORS ---
bg_color = "#FDFBF7"  # Warm off-white (Parchment)
header_green = "#1B4D3E"  # Deep Forest Green
text_dark = "#2C3E50"     # Slate Grey
red_alert = "#C0392B"     # Muted Brick Red
yellow_warn = "#F39C12"   # Goldenrod/Amber
green_safe = "#27AE60"    # Leaf Green
accent_grey = "#BDC3C7"

# Background
fig.patch.set_facecolor(bg_color)
ax.add_patch(patches.Rectangle((0, 0), 8.5, 11, facecolor=bg_color, edgecolor='none'))

# --- HEADER ---
ax.add_patch(patches.Rectangle((0, 9.5), 8.5, 1.5, facecolor=header_green, edgecolor='none'))
ax.text(4.25, 10.6, "THE WINTER WATCHLIST", ha='center', va='center', fontsize=26, fontweight='bold', color='white', fontname='DejaVu Sans')
ax.text(4.25, 10.15, "A Homeowner's Guide to Tree Health & Safety", ha='center', va='center', fontsize=14, color='#E8F6F3', fontname='DejaVu Sans')

# --- THE HOOK (STATS) ---
# White box overlay for stats
ax.add_patch(patches.FancyBboxPatch((0.5, 8.6), 7.5, 0.8, facecolor='white', edgecolor=accent_grey, boxstyle='round,pad=0.1'))

stats_text = (
    "DID YOU KNOW?\n"
    "• Reactive removal costs 3-4x more than preventive maintenance.\n"
    "• Healthy trees add 10-15% to your property value."
)
ax.text(4.25, 9.0, stats_text, ha='center', va='center', fontsize=10, color=text_dark, linespacing=1.6)

# --- SECTION 1: INSPECTION ZONES (Side by Side) ---

# Left Column: TRUNK & BASE
ax.text(2.2, 8.1, "TRUNK & BASE", ha='center', fontsize=14, fontweight='bold', color=header_green)
ax.plot([0.5, 3.9], [8.0, 8.0], color=header_green, linewidth=2) # Underline

trunk_text = (
    "Inspect for:\n\n"
    "⚠ DEEP CRACKS\n"
    "Vertical splits > 1/4 inch wide.\n"
    "Can fail under snow weight.\n\n"
    "⚠ FUNGUS / MUSHROOMS\n"
    "Growth at the base often signals\n"
    "internal rot or hollow trunks.\n\n"
    "⚠ LEANING\n"
    "Fresh soil cracks or lifted roots\n"
    "opposite the lean = unstable."
)
ax.text(0.5, 6.2, trunk_text, ha='left', va='center', fontsize=10, color=text_dark, linespacing=1.5)


# Right Column: BRANCHES & CANOPY
ax.text(6.3, 8.1, "BRANCHES & CANOPY", ha='center', fontsize=14, fontweight='bold', color=header_green)
ax.plot([4.6, 8.0], [8.0, 8.0], color=header_green, linewidth=2) # Underline

canopy_text = (
    "Inspect for:\n\n"
    "⚠ HANGING LIMBS\n"
    "'Widow makers' detached but\n"
    "stuck in the canopy.\n\n"
    "⚠ DEAD WOOD\n"
    "Branches with no buds/leaves.\n"
    "Brittle wood snaps easily.\n\n"
    "⚠ V-SHAPED UNIONS\n"
    "Deep 'V' connections are weak.\n"
    "Prone to splitting in ice storms."
)
ax.text(4.6, 6.2, canopy_text, ha='left', va='center', fontsize=10, color=text_dark, linespacing=1.5)

# Divider Line
ax.plot([0.5, 8.0], [4.8, 4.8], color=accent_grey, linewidth=1, linestyle='--')

# --- SECTION 2: THE ACTION PLAN (Traffic Light) ---
ax.text(4.25, 4.4, "YOUR ACTION PLAN", ha='center', fontsize=16, fontweight='bold', color=text_dark)

# RED ZONE
ax.add_patch(patches.FancyBboxPatch((0.5, 3.1), 7.5, 0.9, facecolor='#FDEDEC', edgecolor=red_alert, linewidth=2, boxstyle='round,pad=0.1'))
ax.text(0.7, 3.55, "RED: CRITICAL PRIORITY", fontsize=12, fontweight='bold', color=red_alert)
ax.text(4.8, 3.55, "Action: Call Immediately (24-48 Hrs)", fontsize=11, fontweight='bold', color=text_dark, ha='center')
ax.text(0.7, 3.25, "Triggers: Heaving soil, deep trunk splits, hanging branches over roof/driveway.", fontsize=9, color=text_dark)

# YELLOW ZONE
ax.add_patch(patches.FancyBboxPatch((0.5, 2.0), 7.5, 0.9, facecolor='#FEF9E7', edgecolor=yellow_warn, linewidth=2, boxstyle='round,pad=0.1'))
ax.text(0.7, 2.45, "YELLOW: WATCH & ASSESS", fontsize=12, fontweight='bold', color=yellow_warn)
ax.text(4.8, 2.45, "Action: Schedule Inspection (30 Days)", fontsize=11, fontweight='bold', color=text_dark, ha='center')
ax.text(0.7, 2.15, "Triggers: Dead limbs, minor cracks, codominant (V-shape) stems.", fontsize=9, color=text_dark)

# GREEN ZONE
ax.add_patch(patches.FancyBboxPatch((0.5, 0.9), 7.5, 0.9, facecolor='#E9F7EF', edgecolor=green_safe, linewidth=2, boxstyle='round,pad=0.1'))
ax.text(0.7, 1.35, "GREEN: THRIVING", fontsize=12, fontweight='bold', color=green_safe)
ax.text(4.8, 1.35, "Action: Routine Maintenance", fontsize=11, fontweight='bold', color=text_dark, ha='center')
ax.text(0.7, 1.05, "Triggers: Solid bark, vigorous growth, firm soil. (Time for mulch & prune!)", fontsize=9, color=text_dark)

# --- FOOTER ---
ax.add_patch(patches.Rectangle((0, 0), 8.5, 0.6, facecolor=text_dark, edgecolor='none'))
ax.text(4.25, 0.3, "Provided by MIDWEST ROOTS TREE SERVICES | Omaha, NE", ha='center', va='center', fontsize=10, color='white', fontweight='bold')

# Save
plt.tight_layout()
filename = "Winter_Watchlist_Guide.png"
plt.savefig(filename, dpi=300, bbox_inches='tight')
print(f"Infographic saved as: {filename}")

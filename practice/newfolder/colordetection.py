import cv2
import numpy as np
import pandas as pd
import ast

csv_file = "color_bounds_60_plus.csv"

colors_df = pd.read_csv(csv_file)

print("\nAvailable Colors:")
print("----------------")

available_colors = []

for color in colors_df["color_name"]:
    if color.startswith("red_"):
        main_color = "red"
    else:
        main_color = color

    if main_color not in available_colors:
        available_colors.append(main_color)

for i, color in enumerate(available_colors, start=1):
    print(f"{i}. {color}")

selected_color = input("\nEnter the color you want to detect: ").strip().lower()

if selected_color not in available_colors:
    print("\nColor not found!")
    print("Please enter one of the colors from the list.")
    exit()

selected_rows = []

for _, row in colors_df.iterrows():
    csv_color = row["color_name"]

    if selected_color == "red":
        if csv_color.startswith("red_"):
            selected_rows.append(row)
    elif csv_color == selected_color:
        selected_rows.append(row)

color_ranges = []

for row in selected_rows:
    lower = np.array(ast.literal_eval(row["lower_bound"]), dtype=np.uint8)
    upper = np.array(ast.literal_eval(row["upper_bound"]), dtype=np.uint8)
    color_ranges.append((lower, upper))

print(f"\nSelected color: {selected_color}")
print("Starting camera...")

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: Could not open camera.")
    exit()

while True:
    ret, img = cap.read()

    if not ret:
        print("Error: Failed to grab frame.")
        break

    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    mask = np.zeros(hsv.shape[:2], dtype=np.uint8)

    for lower, upper in color_ranges:
        current_mask = cv2.inRange(hsv, lower, upper)
        mask = cv2.bitwise_or(mask, current_mask)

    mask_inv = cv2.bitwise_not(mask)

    color_parts = cv2.bitwise_and(img, img, mask=mask)

    gray_3channel = cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)

    gray_background = cv2.bitwise_and(gray_3channel, gray_3channel, mask=mask_inv)

    filtered_output = cv2.add(color_parts, gray_background)

    cv2.putText(filtered_output, f"Detected Color: {selected_color}", (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)

    cv2.putText(filtered_output, "Press Q to quit", (20, 75), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)

    cv2.imshow("Color Detection", filtered_output)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        cv2.putText(filtered_output, "Thankyou bye", (20, 75), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        print("Thank you bye!!")
        break

cap.release()
cv2.destroyAllWindows()
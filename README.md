# Health Data Visualizer

A simple, offline Python tool to visualize and score your daily health data (sleep, exercise, screen time, healthy meals).  
No AI, no servers, no fake data – totally transparent and local.

---

## Features / Funktionen

- Reads CSV with daily health data  
- Calculates a clear, interpretable health score (max 120 points)  
- Visualizes score over time in a line chart  
- Works 100% offline, no dependencies beyond matplotlib  

---

## Usage / Nutzung

1. Prepare a CSV file `health_data.csv` with columns:  
   `Date, Sleep_Hours, Exercise_Min, Screen_Hours, Healthy_Meals`

2. Fill your data, e.g.:  
Date,Sleep_Hours,Exercise_Min,Screen_Hours,Healthy_Meals
2025-10-01,7.5,40,3,3
2025-10-02,6.0,20,5,2
2025-10-03,8.0,15,2,4

   
3. Install matplotlib (if not installed):  


5. See your health score average and `health_scores.png` in the folder.

---

## License

MIT License - free to use & modify

---

# MIT License

Copyright (c) 2025 Your Name Here

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:
...
(Standard MIT license text continues)


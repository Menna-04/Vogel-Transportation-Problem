# Transportation Problem using Vogel’s Approximation Method (VAM)

## 📌 Project Overview
This project presents a practical implementation of the Transportation Problem in Operations Research, solved using Vogel’s Approximation Method (VAM).  
The model is inspired by real-world logistics scenarios in petroleum and mining industries, focusing on minimizing transportation costs while satisfying supply and demand constraints.

---

## 🧠 Problem Description
The transportation problem involves distributing goods from multiple sources to multiple destinations:
- Each source has a limited supply capacity  
- Each destination has a fixed demand  
- Transportation costs vary across routes  

The goal is to determine the optimal shipment quantities that:
- Meet all demands  
- Do not exceed supply limits  
- Minimize total transportation cost  

The problem is formulated as a balanced transportation problem.

---

## ⚙️ Method: Vogel’s Approximation Method (VAM)
Vogel’s Approximation Method is a heuristic approach used to generate a near-optimal initial solution.

### Why VAM?
- Considers cost differences using penalty values  
- Avoids poor early allocation decisions  
- Produces solutions close to optimal  

---

## 🧩 Algorithm Steps
1. Calculate penalty values for each row and column  
2. Select the row or column with the highest penalty  
3. Allocate the maximum possible amount to the lowest-cost cell  
4. Update supply and demand  
5. Repeat until all requirements are satisfied  

---

## 🏭 Real-World Context
- Sources represent production sites (e.g., oil fields or mining sites)  
- Destinations represent refineries or industrial facilities  
- Costs reflect real operational expenses such as fuel, labor, and maintenance  

This approach helps reduce logistics costs and improve operational efficiency.

---

## 🎨 GUI / Visualization
The graphical interface can be accessed here: [View GUI](https://tpdherg86z.skywork.website)

> Note: The interface is pre-built and included for visualization purposes. The core logic (Vogel's Approximation Method) is authored by our project team.

---

## 🛠 Technologies Used
- Python  
- NumPy / Pandas (if applicable)

---

## 📈 Output
- Allocation matrix showing shipment quantities
- Total transportation cost

## 📝 Notes
- This implementation focuses on obtaining an efficient initial solution
- The solution can be further optimized using methods such as MODI
- ⭐ Feel free to explore or build upon this project

---

## ▶️ How to Run
```bash
python vogel.py

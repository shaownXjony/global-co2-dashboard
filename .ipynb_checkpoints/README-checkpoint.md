# 🌍 Global CO₂ Emissions Dashboard

<div align="center">

![Dashboard Banner](assets/banner.png)

**An interactive data visualization platform for exploring historical global CO₂ emissions and climate trends**

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)
[![Dash](https://img.shields.io/badge/Dash-2.0%2B-00D4FF.svg)](https://dash.plotly.com/)
[![Plotly](https://img.shields.io/badge/Plotly-5.0%2B-3F4F75.svg)](https://plotly.com/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Data Source](https://img.shields.io/badge/Data-Our%20World%20in%20Data-orange.svg)](https://ourworldindata.org/)

[Demo](#-demo) • [Features](#-features) • [Quick Start](#-quick-start) • [Documentation](#-documentation)

</div>

---

## 📋 Table of Contents

- [Overview](#-overview)
- [Demo](#-demo)
- [Features](#-features)
- [Dataset Information](#-dataset-information)
- [Quick Start](#-quick-start)
- [Project Structure](#-project-structure)
- [Usage Guide](#-usage-guide)
- [Validation & Testing](#-validation--testing)
- [Technologies Used](#-technologies-used)
- [Contributing](#-contributing)
- [License](#-license)
- [Contact](#-contact)

---

## 🎯 Overview

The **Global CO₂ Emissions Dashboard** is a comprehensive data visualization tool that transforms complex climate data into actionable insights. Built with Python and Plotly Dash, this interactive application allows researchers, policymakers, and climate enthusiasts to explore over 270 years of emissions data across 200+ countries.

**Key Capabilities:**
- Analyze historical emission trends from 1750 to 2023
- Compare emissions across countries and continents
- Explore relationships between GDP and carbon output
- Identify top emitters and emerging patterns
- Export customized datasets for further analysis

---

## 🎬 Demo

### Global Emissions Trends
Track worldwide emission patterns and identify critical periods in climate history.

![Global Trend](assets/global_trend.png)

---

### Top Emitters Analysis
Compare leading CO₂ producers with dynamic visualizations and rankings.

![Top Emitters 2023](assets/top_emitters_2023.png)

---

### Per Capita Emissions
Analyze emissions on a per-person basis to understand efficiency and lifestyle impacts.

![Top Per Capita 2023](assets/top_percap_2023.png)

---

### Continental Trends
Explore emission patterns across different continents and regions over time.

![Continent Trends](assets/continent_trends.png)

---

### GDP vs Emissions Correlation
Discover the relationship between economic growth and carbon output using log-log scaling.

![GDP vs CO2 2023](assets/gdp_vs_co2_2023.png)

---

### Correlation Analysis
Understand complex relationships between different emission metrics and economic indicators.

![Correlation Matrix](assets/correlation_matrix.png)

---

## ✨ Features

### 🗺️ **Interactive Visualizations**
- **Global Trend Analysis** – Track emissions from 1750 to 2023
- **Top N Emitters Chart** – Ranked comparison of highest emitters (customizable 5-20)
- **Per Capita Metrics** – Analyze emissions efficiency by population
- **Continental Breakdown** – Regional emission patterns and trends
- **GDP vs CO₂ Scatter Plot** – Economic correlation analysis with log-log scaling
- **Correlation Matrix** – Multi-variable relationship heatmap

### 🎛️ **Dynamic Filtering & Controls**
- Year range selection (1750–2023)
- Continent filtering (single or multiple)
- Emission metric toggle (total vs per capita)
- Adjustable top N ranking (5–20 countries)
- Multi-country comparison in time series

### 📊 **Data Management**
- CSV export functionality for filtered datasets
- Built-in caching for optimal performance
- Real-time data updates based on filter selections
- Data validation and quality checks

### 🎨 **User Experience**
- Responsive layout for all screen sizes
- Custom styling with professional color schemes
- Intuitive controls and interactive tooltips
- Fast load times with optimized rendering
- Clean, modern interface design

---

## 🗄️ Dataset Information

### Source
- **Provider:** [Our World in Data – CO₂ & Greenhouse Gas Emissions](https://ourworldindata.org/co2-and-greenhouse-gas-emissions)
- **License:** [Creative Commons BY 4.0](https://creativecommons.org/licenses/by/4.0/)
- **Coverage:** 1750–2023 (273 years)
- **Countries:** 200+ nations and territories
- **Last Updated:** 2023

### Data Schema

| Column | Type | Description |
|:-------|:-----|:------------|
| `country` | String | Country or region name |
| `continent` | String | Continent classification |
| `year` | Integer | Year of observation (1750–2023) |
| `co2` | Float | Total CO₂ emissions (million tonnes) |
| `co2_per_capita` | Float | Per capita emissions (tonnes/person) |
| `gdp` | Float | Gross Domestic Product (USD) |
| `population` | Integer | Total population |

### Data Quality Assurance
✅ **273 years** of historical data  
✅ **Zero missing values** in core metrics  
✅ **Validated ranges** – no negative emissions  
✅ **Consistent formatting** across all records  
✅ **Cross-referenced** with multiple sources

---

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip package manager
- 200MB free disk space
- Modern web browser (Chrome, Firefox, Safari, Edge)

### Installation

#### 1️⃣ Clone the Repository
```bash
git clone https://github.com/<your-username>/global-co2-dashboard.git
cd global-co2-dashboard
```

#### 2️⃣ Create Virtual Environment
```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# macOS/Linux
python3 -m venv .venv
source .venv/bin/activate
```

#### 3️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

#### 4️⃣ Launch the Dashboard
```bash
python app/app.py
```

#### 5️⃣ Open in Browser
Navigate to: **http://127.0.0.1:8050**
![Live Demo](assets/live_demo.png)

The dashboard should now be running locally on your machine!

### Docker Installation (Alternative)
```bash
# Build the image
docker build -t co2-dashboard .

# Run the container
docker run -p 8050:8050 co2-dashboard

# Access at http://localhost:8050
```

---

## 📂 Project Structure

```
global-co2-dashboard/
│
├── 📁 app/
│   ├── app.py                 # Main Dash application
│   └── __init__.py
│
├── 📁 assets/
│   ├── style.css              # Custom CSS styling
│   ├── banner.png             # Dashboard banner
│   ├── global_trend.png       # Demo screenshot
│   ├── top_emitters_2023.png  # Demo screenshot
│   ├── top_percap_2023.png    # Demo screenshot
│   ├── continent_trends.png   # Demo screenshot
│   ├── gdp_vs_co2_2023.png    # Demo screenshot
│   └── correlation_matrix.png # Demo screenshot
│
├── 📁 data/
│   ├── raw_global_co2.csv     # Original dataset from OWID
│   └── cleaned_global_co2.csv # Processed dataset
│
├── 📁 notebooks/
│   ├── 00_project_setup.ipynb
│   ├── 01_data_understanding.ipynb
│   ├── 02_data_cleaning_plan.ipynb
│   ├── 03_data_cleaning_and_enrichment.ipynb
│   ├── 04_exploratory_data_analysis.ipynb
│   └── 05_dashboard_ux_prototyping.ipynb
│
├── 📁 docs/
│   └── ui_spec.md             # UI specifications
│
├── 📁 tests/
│   ├── test_kpis.py
│   └── test_data_integrity.py
│
├── requirements.txt           # Python dependencies
├── .gitignore                 # Git ignore rules
└── README.md                  # This file
```

---

## 📖 Usage Guide

### Basic Navigation

1. **Select Year Range** – Use the year slider to focus on specific time periods
2. **Filter by Continent** – Choose one or multiple continents from the dropdown
3. **Toggle Metric** – Switch between total emissions and per capita emissions
4. **Adjust Top N** – Change the number of top emitters displayed (5-20)
5. **Select Countries** – Pick specific nations for detailed time-series comparison

### Advanced Features

#### Export Filtered Data
Click the **"Download CSV"** button to export your current filtered dataset for offline analysis in Excel, R, or other tools.

#### Interactive Tooltips
Hover over any data point in the visualizations to see detailed information including:
- Exact emission values
- Year and country name
- GDP and population data
- Contextual insights

#### Zoom and Pan
- **Zoom:** Click and drag to select a region on any chart
- **Pan:** Hold Shift and drag to move around
- **Reset:** Double-click to return to default view

---

## ✅ Validation & Testing

### Data Quality Checks
✅ No missing values in critical columns  
✅ All emission values non-negative  
✅ Year range verified (1750–2023)  
✅ Country-continent mappings validated  
✅ GDP and population data cross-referenced  
✅ Outlier detection and handling

### Dashboard Testing
✅ All filters functional and responsive  
✅ Charts render correctly across browsers  
✅ Mobile responsiveness verified  
✅ Export functionality tested  
✅ Performance benchmarked (<2s load time)  
✅ Memory usage optimized


## 🛠️ Technologies Used

### Core Framework
- **[Python 3.8+](https://www.python.org/)** – Primary programming language
- **[Dash 2.0+](https://dash.plotly.com/)** – Interactive web application framework
- **[Plotly 5.0+](https://plotly.com/)** – Advanced data visualization library

### Data Processing
- **[Pandas](https://pandas.pydata.org/)** – Data manipulation and analysis
- **[NumPy](https://numpy.org/)** – Numerical computing

### Web Technologies
- **HTML5** – Semantic markup
- **CSS3** – Custom styling and responsive design
- **JavaScript** – Interactive components (via Plotly)

### Additional Libraries
- **Flask** – Web server backbone (via Dash)
- **Gunicorn** – Production WSGI server (for deployment)

---

## 🤝 Contributing

Contributions are welcome! Whether you're fixing bugs, adding features, or improving documentation, your help is appreciated.

### How to Contribute

1. **Fork** the repository
2. **Create** a feature branch
   ```bash
   git checkout -b feature/AmazingFeature
   ```
3. **Commit** your changes
   ```bash
   git commit -m 'Add some AmazingFeature'
   ```
4. **Push** to the branch
   ```bash
   git push origin feature/AmazingFeature
   ```
5. **Open** a Pull Request

### Development Guidelines
- Follow **PEP 8** style guidelines
- Add **tests** for new features
- Update **documentation** as needed
- Ensure all tests **pass** before submitting
- Write clear, descriptive commit messages

### Ideas for Contributions
- Add new visualization types
- Implement additional filtering options
- Improve mobile responsiveness
- Add data export formats (JSON, Excel)
- Enhance performance optimizations
- Create additional Jupyter notebook analyses

---

## 📄 License

This project is licensed under the **MIT License** – see the [LICENSE](LICENSE) file for complete details.

### Data License
The dataset is provided by **Our World in Data** under [Creative Commons BY 4.0](https://creativecommons.org/licenses/by/4.0/). 

**Attribution:** Please cite the data source when using or sharing:
> Hannah Ritchie, Pablo Rosado and Max Roser (2023) - "CO₂ and Greenhouse Gas Emissions" Published online at OurWorldInData.org. Retrieved from: 'https://ourworldindata.org/co2-and-greenhouse-gas-emissions'

---

## 📧 Contact

**Md. Shaown Rahman**  
*Data Enthusiast

[![Portfolio](https://img.shields.io/badge/Portfolio-Visit-blue?style=for-the-badge&logo=google-chrome)](https://your-portfolio-link.com)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0077B5?style=for-the-badge&logo=linkedin)](https://linkedin.com/in/your-profile)
[![Email](https://img.shields.io/badge/Email-Contact-red?style=for-the-badge&logo=gmail)](mailto:your.email@example.com)
[![GitHub](https://img.shields.io/badge/GitHub-Follow-181717?style=for-the-badge&logo=github)](https://github.com/your-username)

**Project Link:** [https://github.com/your-username/global-co2-dashboard](https://github.com/your-username/global-co2-dashboard)

---

## 🙏 Acknowledgments

- **[Our World in Data](https://ourworldindata.org/)** for providing comprehensive, freely available emissions data
- **[Plotly](https://plotly.com/)** for the powerful visualization framework
- **[Dash Community](https://community.plotly.com/)** for excellent support and resources
- The **open-source community** for invaluable tools and libraries

---

## 🌟 Show Your Support

If you find this project helpful or interesting:

- ⭐ **Star** this repository
- 🍴 **Fork** it for your own projects
- 📢 **Share** it with others interested in climate data
- 🐛 **Report bugs** or suggest features via Issues
- 💡 **Contribute** improvements via Pull Requests

---

<div align="center">

**Made with ❤️ for climate action and data transparency**

*Last Updated: November 2025*

</div>
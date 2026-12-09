# Khaja Waseem Uddin — Portfolio

A responsive personal portfolio and collection of applied frontend, computer-vision, and data-science projects.

## Live website

- [Waseem OS portfolio](https://waseem-portfolio-ebon.vercel.app/)
- [Portfolio repository](https://github.com/khajawaseemuddin/waseem-portfolio)

## Featured projects

| Project | Focus | Repository |
| --- | --- | --- |
| Vehicle Detection & Digital Challan | Computer vision, speed detection, plate recognition | [VehiclePrototype](https://github.com/khajawaseemuddin/VehiclePrototype) |
| Student Performance Analysis | EDA and pass/fail classification | [Project files](data-projects/student-performance-analysis/) |
| Bike Sharing Demand Analysis | Time-aware EDA and regression | [Project files](data-projects/bike-sharing-demand/) |
| Bank Marketing Classification | Leakage-aware imbalanced classification | [Project files](data-projects/bank-marketing-classification/) |

## Technologies

- HTML5 and CSS3
- JavaScript
- Python
- pandas and NumPy
- Matplotlib and seaborn
- scikit-learn
- Git and GitHub
- Vercel

## Certifications

- [AWS Partner: Generative AI Essentials - Training Badge](https://www.credly.com/badges/777d0836-0567-40ba-aa31-8dcc3fd1da03/linked_in?t=tbf7pj)
- AWS SimuLearn: Create an AI Smart Assistant — Amazon Web Services, issued March 2026
- AWS SimuLearn: Secure Conversational AI with Guardrails — Amazon Web Services, issued March 2026
- Amazon Q Developer: Getting Started — Amazon Web Services, issued February 2026
- AWS SimuLearn: Explore the Amazon Bedrock Playgrounds — Amazon Web Services, issued February 2026
- Essentials of Prompt Engineering — Amazon Web Services, issued February 2026
- Introduction to Generative AI – Art of the Possible — Amazon Web Services, issued January 2026
- [CSS And Javascript Crash Course](https://www.udemy.com/certificate/UC-d5c14305-71da-4262-9878-631b0f823fa9/) — Udemy, issued June 2024
- [Learn Coding with Java from Scratch: Essential Training](https://www.udemy.com/certificate/UC-b291862a-36ff-445e-b1dc-5c43269f63e4/) — Udemy, issued May 2024
- [Data Structures and OOP with C++](https://www.udemy.com/certificate/UC-c37d8d60-e43e-4144-b653-27fa7c063114/) — Udemy, issued May 2024

## Repository structure

```text
portfolio/
|-- index.html
|-- style.css
|-- script.js
|-- assets/
|   |-- images/
|   `-- icons
`-- data-projects/
    |-- student-performance-analysis/
    |-- bike-sharing-demand/
    `-- bank-marketing-classification/
```

## Data-project overview

The projects under `data-projects/` are reproducible portfolio learning exercises created in December 2026. They download public UCI datasets, perform real analysis, and generate charts and metrics locally.

- [Data-project overview](data-projects/README.md)
- [Student performance](data-projects/student-performance-analysis/README.md)
- [Bike sharing](data-projects/bike-sharing-demand/README.md)
- [Bank marketing](data-projects/bank-marketing-classification/README.md)

## Run the website locally

```powershell
cd portfolio-main/portfolio-main
python -m http.server 5500
```

Open `http://localhost:5500`.

## Run the data projects

Python 3.10 or newer is recommended. For example:

```powershell
cd data-projects/student-performance-analysis
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python analyze.py
```

Repeat the setup and script names shown in each project README.

## Deployment

The portfolio can be deployed from this repository using GitHub Pages or Vercel. The separate desktop-style portfolio is maintained in [waseem-portfolio](https://github.com/khajawaseemuddin/waseem-portfolio).

## Contact

- Email: [waseemu4466@gmail.com](mailto:waseemu4466@gmail.com)
- GitHub: [khajawaseemuddin](https://github.com/khajawaseemuddin)
- LinkedIn: [Khaja Waseem Uddin](https://www.linkedin.com/in/khaja-waseem-uddin-a50b22362/)

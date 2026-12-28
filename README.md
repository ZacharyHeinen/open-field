# Open Field

Making factory farming data as transparent, accessible, and shareable as possible.

## Goals

- **Transparency:** Aggregate, clean, and present public factory farming data (e.g., facility locations, environmental impacts, regulatory records, production statistics) in a clear, verifiable format.
- **Accessibility:** Turn dense, hard-to-find spreadsheets and government reports into an intuitive web interface that anyone can explore without a technical background.
- **Easy Sharing:** Make specific data views, charts, and findings effortless to link, embed, or export so journalists, researchers, and advocates can spread the word.
- **Open & Reproducible:** Keep the data pipeline open-source so anyone can audit where the numbers come from and how they are processed.

## Project Structure

```text
open-field/
├── pipeline/    # Python scripts for fetching, cleaning, and processing data
└── web/         # Frontend application (Vite + TypeScript)

## Data Sources

- **USDA NASS**
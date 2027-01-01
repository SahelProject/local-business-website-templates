# Local Business Website Templates

[![check](https://github.com/SahelProject/local-business-website-templates/actions/workflows/check.yml/badge.svg)](https://github.com/SahelProject/local-business-website-templates/actions/workflows/check.yml)

Multi-page demo websites for six types of local business, generated from one Python script. Plain HTML, CSS and JavaScript: no framework, no npm dependencies and no build tools beyond Python 3.

Live demos: **[sahelproject.es/demos](https://sahelproject.es/demos/)**

| | | |
|---|---|---|
| ![Barbershop](docs/img/barberia.jpg)<br>[Barbershop](https://sahelproject.es/demos/barberia/) | ![Beauty salon](docs/img/salon-belleza.jpg)<br>[Beauty salon](https://sahelproject.es/demos/salon-belleza/) | ![Dental clinic](docs/img/clinica-dental.jpg)<br>[Dental clinic](https://sahelproject.es/demos/clinica-dental/) |
| ![Gym](docs/img/gimnasio.jpg)<br>[Gym](https://sahelproject.es/demos/gimnasio/) | ![Restaurant](docs/img/restaurante.jpg)<br>[Restaurant](https://sahelproject.es/demos/restaurante/) | ![Real estate](docs/img/inmobiliaria.jpg)<br>[Real estate](https://sahelproject.es/demos/inmobiliaria/) |

> **¿Tienes un negocio y quieres una web así?** Pide una [revisión gratis](https://sahelproject.es/#revision-gratis) o mira los [precios](https://sahelproject.es/#pricing).

The site content is in Spanish. The businesses, prices and listings are examples.

## What is included

- Three versions of every site: one page, five pages, and a full version with booking, with a bar to switch between them
- A layout of its own for each trade: price board, arch portrait, treatment list, class timetable, printed menu, home search
- "Open now" label and bookable days and times, both worked out from the opening hours
- Four-step booking that opens WhatsApp with the request already written, shows what the business receives, and saves a calendar file
- Price estimator, group menu calculator, and a mortgage calculator for real estate
- Category filters, photo viewer with keyboard control, and a map that loads only on request
- Responsive layout, a skip link, and support for `prefers-reduced-motion`
- `LocalBusiness` structured data

## Run it

```bash
python build.py                # writes the pages into demos/
python check.py                # checks links, headings, titles and alt text
python -m http.server 8000     # then open http://localhost:8000/demos/
```

Links are absolute (`/demos/...`), so serve the repository from the root of a domain.

## How it works

| File | Purpose |
|---|---|
| `demos_data.py` | Content and theme of each business: texts, services, colours, fonts |
| `demos_extra.py` | Layout, photos, opening hours and plan details of each business |
| `demos_icons.py` | Line icons from [Lucide](https://lucide.dev), ISC License |
| `build.py` | Page templates. Turns the data into static HTML |
| `demos/sector.css`, `demos/sector.js` | Shared styles and behaviour |
| `demos/demo-kit.js` | Demo notice bar and AI assistant widget |
| `check.py` | Site checks, also run by GitHub Actions |

To change a site, edit its entry in `demos_data.py` or `demos_extra.py` and run `build.py` again.

## Limits

- Bookings and forms only open WhatsApp. There is no calendar, database or payment.
- The AI assistant needs a backend at `/api/agent/execute`, which is not in this repository. It works on the live demos; locally it shows an error message.
- Photos load from Unsplash and fonts from Google Fonts, so an internet connection is needed.

## Author

Built by [Sahel Yahya](https://sahelproject.es), web designer in Madrid, using AI-assisted development.

## License

All rights reserved. The code is public for viewing and evaluation only. See [LICENSE](LICENSE).

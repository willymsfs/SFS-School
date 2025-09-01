import datetime
import calendar
import random
from collections import defaultdict
import html

# --- DATA CONSTANTS AND CONFIGURATION ---

START_YEAR = 2018
END_YEAR = 2025
MISSED_MASSES_PER_YEAR = 11
PERSONAL_MASSES_PER_MONTH = 3
DATE_FORMAT = '%d-%m-%Y'

# --- DATA PROVIDED BY THE USER ---

# 1. Bulk Mass Intentions Received
BULK_MASSES_DATA = [
    {'reception_date': '03-01-2018', 'count': 300, 'source': 'Province', 'id': 'A'},
    {'reception_date': '12-02-2019', 'count': 300, 'source': 'Province', 'id': 'B'},
    {'reception_date': '22-12-2020', 'count': 300, 'source': 'Province', 'id': 'C'},
    {'reception_date': '26-01-2022', 'count': 300, 'source': 'Province', 'id': 'D'},
    {'reception_date': '05-06-2022', 'count': 100, 'source': 'Generalate', 'id': 'E'},
    {'reception_date': '23-08-2023', 'count': 300, 'source': 'Province', 'id': 'F'},
    {'reception_date': '29-06-2024', 'count': 300, 'source': 'Province', 'id': 'G'},
    {'reception_date': '13-07-2025', 'count': 300, 'source': 'Province', 'id': 'H'},
]

# 2. Deceased Members Masses (Already Celebrated, treated as fixed historical events)
DECEASED_MASSES_DATA = [
    {'name': "Fr. Varghese Elanjipuram", 'celebration_date': '09-01-2016'},
    {'name': "Fr. Panthalany Varkey", 'celebration_date': '24-02-2016'},
    {'name': "Fr. Chempalakunnel Kurian", 'celebration_date': '18-03-2016'},
    {'name': "Fr. William John D'Silva", 'celebration_date': '23-03-2016'},
    {'name': "Fr. Joseph T. P. Thalachirakuzhiyil", 'celebration_date': '05-04-2016'},
    {'name': "Fr. John Rodrigues", 'celebration_date': '15-05-2016'},
    {'name': "Fr. G. Dominic Savio", 'celebration_date': '03-07-2016'},
    {'name': "Fr. Jose Thenganakunnel", 'celebration_date': '18-07-2016'},
    {'name': "Fr. Melchiades Dalgado", 'celebration_date': '26-07-2016'},
    {'name': "Fr. Alexander Kottathil", 'celebration_date': '09-08-2016'},
    {'name': "Bro. George Clement Anthony", 'celebration_date': '31-08-2016'},
    {'name': "Fr. Sayu Cheruvil", 'celebration_date': '02-09-2016'},
    {'name': "Fr. Annem Joji Reddy", 'celebration_date': '02-09-2016'},
    {'name': "Fr. Luke Cheruvil", 'celebration_date': '07-10-2016'},
    {'name': "Fr. John De Vore", 'celebration_date': '25-11-2016'},
    {'name': "Bro. Job Poovathumootil", 'celebration_date': '28-11-2016'},
    {'name': "Fr. Louis Brugger", 'celebration_date': '02-12-2016'},
    {'name': "Fr. Simon William Rodrigues", 'celebration_date': '19-01-2017'},
    {'name': "Fr. Camile Meynet", 'celebration_date': '25-01-2017'},
    {'name': "Fr. George Nellikunnel", 'celebration_date': '28-01-2017'},
    {'name': "Fr. Zacharias Mannukuzhuzhumpil", 'celebration_date': '28-01-2017'},
    {'name': "Fr. Ephrem Velamparambil", 'celebration_date': '31-01-2017'},
    {'name': "Bro. Antony Chalackal", 'celebration_date': '06-06-2017'},
    {'name': "Fr. Antony Lopez", 'celebration_date': '03-09-2017'},
    {'name': "Fr. Théodore Vannay", 'celebration_date': '14-09-2017'},
    {'name': "Fr. André Kieffer", 'celebration_date': '10-01-2018'},
    {'name': "Fr. O. V. Zacherias", 'celebration_date': '11-01-2018'},
    {'name': "His Grace Rt. Rev. Dr. K. Mariadas", 'celebration_date': '28-02-2018'},
    {'name': "Fr. S. Pilavendran", 'celebration_date': '24-03-2018'},
    {'name': "Fr. Thomas Illikkattil", 'celebration_date': '26-03-2018'},
    {'name': "Bro. Jacob Vattachira", 'celebration_date': '11-04-2018'},
    {'name': "Fr. Joseph Kunnappally", 'celebration_date': '10-01-2019'},
    {'name': "Fr. Abraham Puthussery", 'celebration_date': '31-01-2019'},
    {'name': "Fr. P.C. Paul", 'celebration_date': '26-02-2019'},
    {'name': "Fr. Joseph Vichatt", 'celebration_date': '08-03-2019'},
    {'name': "Fr. Stephen Marayikulam (Jr.)", 'celebration_date': '08-03-2019'},
    {'name': "Bro. Emmanuel Cyrille Etaba Bivina", 'celebration_date': '28-03-2019'},
    {'name': "Fr. Anthony D'Souza (Sr.)", 'celebration_date': '23-04-2019'},
    {'name': "Fr. Armind Nazareth", 'celebration_date': '04-05-2019'},
    {'name': "Fr. Xavier Michael", 'celebration_date': '27-05-2019'},
    {'name': "Fr. Wilson Kottam", 'celebration_date': '09-11-2019'},
    {'name': "Fr. Michael D'Souza", 'celebration_date': '23-11-2019'},
    {'name': "Fr. Mathew Kalathungal", 'celebration_date': '24-11-2019'},
    {'name': "Fr. Antony Mookenthottam", 'celebration_date': '05-01-2020'},
    {'name': "Fr. Daniel Alfonso", 'celebration_date': '17-03-2020'},
    {'name': "Fr. Kurian Cheriankalayil", 'celebration_date': '17-07-2020'},
    {'name': "Fr. Martin Griffin", 'celebration_date': '20-08-2020'},
    {'name': "Fr. Mathew Chavely", 'celebration_date': '07-09-2020'},
    {'name': "Fr. Thomas Vadkumpadam", 'celebration_date': '08-10-2020'},
    {'name': "Fr. Julian Kodigandala", 'celebration_date': '11-10-2020'},
    {'name': "Fr. Pakki Devadas", 'celebration_date': '19-10-2020'},
    {'name': "Fr. Paul Ernest Vulliod", 'celebration_date': '06-11-2020'},
    {'name': "Fr. Jules Seppy", 'celebration_date': '12-11-2020'},
    {'name': "Bro. Raphael Xalao", 'celebration_date': '06-01-2021'},
    {'name': "Fr. Alwyn Zothansanga", 'celebration_date': '24-01-2021'},
    {'name': "Fr. Joseph Salvador Denis", 'celebration_date': '29-03-2021'},
    {'name': "Bro. Mathew Thudianplackal", 'celebration_date': '03-04-2021'},
    {'name': "Fr. Rijo Francis Mechery", 'celebration_date': '14-05-2021'},
    {'name': "Fr. Joseph Edacherry Pauvath", 'celebration_date': '19-05-2021'},
    {'name': "Fr. Thomas Vazhayil", 'celebration_date': '10-06-2021'},
    {'name': "Fr. Anish Mundiyanickal", 'celebration_date': '11-06-2021'},
    {'name': "Fr. Sean Fleury", 'celebration_date': '07-08-2021'},
    {'name': "Fr. Devasia Ayalukkunnel", 'celebration_date': '01-09-2021'},
    {'name': "Fr. Varghese Puthuparambil", 'celebration_date': '01-09-2021'},
    {'name': "Fr. Augustine Olickal", 'celebration_date': '29-11-2021'},
    {'name': "Bro. Michael Olickal", 'celebration_date': '14-12-2021'},
    {'name': "Fr. Claude Morel", 'celebration_date': '17-01-2022'},
    {'name': "Fr. Sushant Mantri", 'celebration_date': '18-01-2022'},
    {'name': "Fr. Emile Mayoraz", 'celebration_date': '01-02-2022'},
    {'name': "Fr. Mathew Alapatt", 'celebration_date': '19-03-2022'},
    {'name': "Fr. Philip Souriamkuzhy", 'celebration_date': '02-04-2022'},
    {'name': "Fr. Sudhir John Kullu", 'celebration_date': '20-05-2022'},
    {'name': "Fr. Sebastian Kuzhupuil", 'celebration_date': '28-06-2022'},
    {'name': "Fr. Mathew Mannukuzhumpil", 'celebration_date': '10-08-2022'},
    {'name': "Fr. Ganji Bala Joji", 'celebration_date': '18-10-2022'},
    {'name': "Fr. Francis Stephen", 'celebration_date': '22-10-2022'},
    {'name': "Fr. Tomy Thekkel", 'celebration_date': '12-11-2022'},
    {'name': "Fr. Thomas Kizhakkayil", 'celebration_date': '15-11-2022'},
    {'name': "Fr. Noel Rebello", 'celebration_date': '04-12-2022'},
    {'name': "Fr. Reddy Joseph", 'celebration_date': '26-01-2023'},
    {'name': "Fr. Bernard Caszo", 'celebration_date': '13-03-2023'},
    {'name': "Fr. Aloysius Kuzhuppallil", 'celebration_date': '26-03-2023'},
    {'name': "Fr. Cyriac Velikkettel", 'celebration_date': '26-03-2023'},
    {'name': "Bro. George Ettackakunnel", 'celebration_date': '31-03-2023'},
    {'name': "Fr. Abba M'toudjiel", 'celebration_date': '17-04-2023'},
    {'name': "Fr. Jerry Misquith", 'celebration_date': '02-05-2023'},
    {'name': "Fr. Cyriac Nellikunnel", 'celebration_date': '08-06-2023'},
    {'name': "Fr. Joseph Pulickal", 'celebration_date': '17-08-2023'},
    {'name': "Fr. Saji Tharayil", 'celebration_date': '20-08-2023'},
    {'name': "Fr. Francis Xavier Narisetty", 'celebration_date': '12-09-2023'},
    {'name': "Fr. Lucien Gurliat", 'celebration_date': '29-10-2023'},
    {'name': "Fr. Peregrino Da'silva", 'celebration_date': '12-11-2023'},
    {'name': "Fr. Mariadas Sesetti", 'celebration_date': '14-01-2024'},
    {'name': "Fr. Joseph Charles Pednekar", 'celebration_date': '16-02-2024'},
    {'name': "Fr. Jose Puthiyaparambil", 'celebration_date': '04-05-2024'},
]

# 3. Personal Recurring Anniversaries
ANNIVERSARY_DATA = [
    {'day': 18, 'month': 1, 'event': "My Ordination Anniversary", 'start_year': 2020},
    {'day': 27, 'month': 8, 'event': "Dada's Death Anniversary", 'start_year': 2020},
    {'day': 18, 'month': 12, 'event': "Mummy's Death Anniversary", 'start_year': 2020},
]

# 4. Personal Recurring Birthdays
BIRTHDAY_DATA = [
    {'day': 18, 'month': 1, 'event': "Gladwin's Birthday"},
    {'day': 16, 'month': 2, 'event': "Dominic's Birthday"},
    {'day': 24, 'month': 2, 'event': "Savio Vaz' Birthday"},
    {'day': 2, 'month': 3, 'event': "Paritosh's Birthday"},
    {'day': 16, 'month': 3, 'event': "Shlok's Birthday"},
    {'day': 27, 'month': 3, 'event': "Shrawiya's Birthday"},
    {'day': 10, 'month': 4, 'event': "Rutuj's Birthday"},
    {'day': 17, 'month': 4, 'event': "Elizebeth Aunty's Birthday"},
    {'day': 4, 'month': 5, 'event': "Sophie's Birthday"},
    {'day': 3, 'month': 6, 'event': "Girish Mahajan's Birthday"},
    {'day': 11, 'month': 6, 'event': "Jennifer Sonawane's Birthday"},
    {'day': 16, 'month': 6, 'event': "Aviral Sonawane's Birthday"},
    {'day': 1, 'month': 7, 'event': "Eshban's Birthday"},
    {'day': 13, 'month': 8, 'event': "Vijay Sonawane's Birthday"},
    {'day': 16, 'month': 8, 'event': "Sr. Synthia's Birthday"},
    {'day': 18, 'month': 8, 'event': "Abigail and Aliza's Birthday"},
    {'day': 7, 'month': 9, 'event': "Daddy's Birthday"},
    {'day': 11, 'month': 9, 'event': "Theodore's Birthday"},
    {'day': 17, 'month': 9, 'event': "Mummy's Birthday"},
    {'day': 23, 'month': 9, 'event': "Regina's Birthday"},
    {'day': 30, 'month': 9, 'event': "Vijay Joseph's Birthday"},
    {'day': 12, 'month': 10, 'event': "Flory Vaz' Birthday"},
    {'day': 20, 'month': 10, 'event': "Philip Uncle's Birthday"},
    {'day': 30, 'month': 10, 'event': "Prince's Birthday"},
    {'day': 11, 'month': 11, 'event': "Theodore's Birthday"},
    {'day': 12, 'month': 11, 'event': "Anaya's Birthday"},
    {'day': 20, 'month': 11, 'event': "Carmel's Birthday"},
    {'day': 1, 'month': 12, 'event': "Sr. Sherly's Birthday"},
    {'day': 20, 'month': 12, 'event': "Seeba's Birthday"},
]

# 5. Fixed Congregation Feasts
FEAST_DATA = [
    {'day': 24, 'month': 1, 'event': "SFS Feast Day"},
    {'day': 15, 'month': 9, 'event': "For the Intentions of the Congregation"},
    {'day': 30, 'month': 9, 'event': "For the Intentions of the Congregation"},
    {'day': 31, 'month': 12, 'event': "Thanksgiving Mass"},
]

# --- CORE LOGIC ---

class MassDiaryGenerator:
    def __init__(self, start_year, end_year):
        self.start_year = start_year
        self.end_year = end_year
        self.diary = {}
        self.bulk_mass_trackers = {}
        self.bulk_mass_batches = []
        self._initialize_data()

    def _str_to_date(self, date_str):
        return datetime.datetime.strptime(date_str, DATE_FORMAT).date()

    def _initialize_data(self):
        """Loads all user-provided data into structured formats."""
        for batch_data in sorted(BULK_MASSES_DATA, key=lambda x: self._str_to_date(x['reception_date'])):
            batch_id = batch_data['id']
            self.bulk_mass_batches.append({
                'id': batch_id,
                'reception_date': self._str_to_date(batch_data['reception_date']),
                'source': batch_data['source'],
                'total_masses': batch_data['count'],
                'intentions': f"Intentions of the {batch_data['source']} (Batch {batch_id})"
            })
            self.bulk_mass_trackers[batch_id] = {
                'remaining': batch_data['count'],
                'current_serial': batch_data['count'],
            }

    def _get_good_friday(self, year):
        """Calculates the date of Good Friday for a given year."""
        a = year % 19
        b = year // 100
        c = year % 100
        d = b // 4
        e = b % 4
        f = (b + 8) // 25
        g = (b - f + 1) // 3
        h = (19 * a + b - d - g + 15) % 30
        i = c // 4
        k = c % 4
        l = (32 + 2 * e + 2 * i - h - k) % 7
        m = (a + 11 * h + 22 * l) // 451
        month = (h + l - 7 * m + 114) // 31
        day = ((h + l - 7 * m + 114) % 31) + 1
        easter = datetime.date(year, month, day)
        return easter - datetime.timedelta(days=2)

    def _prepare_fixed_masses(self):
        """Pre-populates the diary with all fixed-date masses."""
        for year in range(self.start_year, self.end_year + 1):
            # 1. Congregation Feasts
            for feast in FEAST_DATA:
                self.diary[datetime.date(year, feast['month'], feast['day'])] = {'type': 'Feast', 'intention': feast['event']}

            # 2. Good Friday
            good_friday_date = self._get_good_friday(year)
            self.diary[good_friday_date] = {'type': 'No Mass', 'intention': 'Good Friday'}

            # 3. Recurring Birthdays
            for bday in BIRTHDAY_DATA:
                self.diary[datetime.date(year, bday['month'], bday['day'])] = {'type': 'Birthday', 'intention': bday['event']}

            # 4. Recurring Anniversaries
            for anniv in ANNIVERSARY_DATA:
                if year >= anniv['start_year']:
                    self.diary[datetime.date(year, anniv['month'], anniv['day'])] = {'type': 'Anniversary', 'intention': anniv['event']}

        # 5. One-time Deceased Masses
        for mass in DECEASED_MASSES_DATA:
            celebration_date = self._str_to_date(mass['celebration_date'])
            if self.start_year <= celebration_date.year <= self.end_year:
                self.diary[celebration_date] = {'type': 'Deceased', 'intention': f"For the repose of {mass['name']}"}

    def _schedule_personal_masses(self):
        """Ensures 3 personal masses are scheduled per month."""
        for year in range(self.start_year, self.end_year + 1):
            for month in range(1, 13):
                personal_mass_count = 0
                days_in_month = calendar.monthrange(year, month)[1]

                # Count existing personal masses (birthdays/anniversaries)
                for day in range(1, days_in_month + 1):
                    current_date = datetime.date(year, month, day)
                    if current_date in self.diary and self.diary[current_date]['type'] in ['Birthday', 'Anniversary']:
                        personal_mass_count += 1

                needed = PERSONAL_MASSES_PER_MONTH - personal_mass_count
                if needed > 0:
                    available_days = []
                    for day in range(1, days_in_month + 1):
                        current_date = datetime.date(year, month, day)
                        if current_date not in self.diary:
                            available_days.append(current_date)

                    # Schedule needed masses on random available days
                    for date_to_fill in random.sample(available_days, min(needed, len(available_days))):
                        self.diary[date_to_fill] = {'type': 'Personal', 'intention': 'Personal Intention'}

    def _schedule_missed_days(self):
        """Schedules blank days to represent missed masses."""
        for year in range(self.start_year, self.end_year + 1):
            available_days = []
            start_date = datetime.date(year, 1, 1)
            end_date = datetime.date(year, 12, 31)
            delta = datetime.timedelta(days=1)

            current_date = start_date
            while current_date <= end_date:
                # Can miss a mass on any day that isn't Sunday and is not already filled
                if current_date.weekday() != 6 and current_date not in self.diary:
                    available_days.append(current_date)
                current_date += delta

            for date_to_blank in random.sample(available_days, min(MISSED_MASSES_PER_YEAR, len(available_days))):
                self.diary[date_to_blank] = {'type': 'No Mass', 'intention': 'Missed Mass'}

    def _fill_bulk_masses(self):
        """Fills all remaining empty days with bulk masses."""
        current_date = datetime.date(self.start_year, 1, 1)
        end_date = datetime.date(self.end_year, 12, 31)
        delta = datetime.timedelta(days=1)

        while current_date <= end_date:
            if current_date not in self.diary:
                # Find an active bulk batch to assign
                for batch in self.bulk_mass_batches:
                    tracker = self.bulk_mass_trackers[batch['id']]
                    if tracker['remaining'] > 0 and current_date >= batch['reception_date']:
                        self.diary[current_date] = {
                            'type': f"Bulk {batch['source']}",
                            'intention': batch['intentions'],
                            'serial': tracker['current_serial'],
                            'receipt_date': batch['reception_date'].strftime(DATE_FORMAT),
                            'from_whom': batch['source']
                        }
                        tracker['remaining'] -= 1
                        tracker['current_serial'] -= 1
                        break # Move to next day once a mass is assigned
            current_date += delta

    def generate_full_diary(self):
        """Main method to run the entire diary generation process."""
        print("Step 1: Preparing all fixed masses (Feasts, Birthdays, Deceased...).")
        self._prepare_fixed_masses()
        print("Step 2: Scheduling remaining monthly personal masses.")
        self._schedule_personal_masses()
        print("Step 3: Scheduling missed mass days for each year.")
        self._schedule_missed_days()
        print("Step 4: Filling all remaining days with bulk intentions.")
        self._fill_bulk_masses()
        print("Diary generation logic complete.")

    def render_html(self):
        """Renders the generated diary data into a standalone HTML file."""
        print("Step 5: Rendering final HTML file.")

        html_template = """
        <!DOCTYPE html>
        <html lang="en">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>Mass Intention Diary</title>
            <style>
                body {{ font-family: sans-serif; margin: 0; padding: 0; background-color: #f4f4f4; }}
                header {{ background-color: #333; color: white; padding: 1rem; text-align: center; }}
                nav {{ background-color: #444; padding: 0.5rem; text-align: center; position: sticky; top: 0; z-index: 100; }}
                nav a {{ color: white; margin: 0 15px; text-decoration: none; font-weight: bold; }}
                .container {{ padding: 1rem; }}
                .year-section {{ margin-bottom: 2rem; }}
                h1, h2, h3 {{ color: #333; }}
                table {{ width: 100%; border-collapse: collapse; margin-bottom: 2rem; background-color: white; }}
                th, td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
                th {{ background-color: #f2f2f2; }}
                caption {{ font-size: 1.5em; margin: 0.5em 0; font-weight: bold; caption-side: top; text-align: left; }}
                .progress-bar {{ width: 100%; background-color: #ddd; }}
                .progress {{ height: 24px; color: white; text-align: center; line-height: 24px; }}
                .bg-province {{ background-color: #4CAF50; }}
                .bg-generalate {{ background-color: #2196F3; }}

                /* Mass type colors */
                .type-Feast {{ background-color: #fff0b3; }}
                .type-No-Mass {{ background-color: #fce4e4; }}
                .type-Birthday, .type-Anniversary {{ background-color: #e3f2fd; }}
                .type-Deceased {{ background-color: #e0e0e0; }}
                .type-Personal {{ background-color: #e8f5e9; }}
                .type-Bulk-Province {{ background-color: #dcedc8; }}
                .type-Bulk-Generalate {{ background-color: #cce5ff; }}
            </style>
        </head>
        <body>
            <header><h1>Mass Intention Diary ({start_year}-{end_year})</h1></header>
            <nav>{nav_links}</nav>
            <div class="container">
                <div id="summary">
                    <h2>Bulk Intention Status</h2>
                    {bulk_summary_table}
                </div>
                {yearly_sections}
            </div>
        </body>
        </html>
        """

        nav_links = '<a href="#summary">Summary</a>'
        for year in range(self.start_year, self.end_year + 1):
            nav_links += f' <a href="#{year}">{year}</a>'

        # Create Bulk Summary Table
        bulk_summary_rows = "<tr><th>Batch ID</th><th>Source</th><th>Reception Date</th><th>Total</th><th>Completed</th><th>Remaining</th><th>Progress</th></tr>"
        for batch in self.bulk_mass_batches:
            tracker = self.bulk_mass_trackers[batch['id']]
            completed = batch['total_masses'] - tracker['remaining']
            progress_percent = (completed / batch['total_masses']) * 100 if batch['total_masses'] > 0 else 0
            progress_color = 'bg-province' if batch['source'] == 'Province' else 'bg-generalate'

            bulk_summary_rows += f"""
            <tr>
                <td>{batch['id']}</td>
                <td>{batch['source']}</td>
                <td>{batch['reception_date'].strftime(DATE_FORMAT)}</td>
                <td>{batch['total_masses']}</td>
                <td>{completed}</td>
                <td>{tracker['remaining']}</td>
                <td>
                    <div class="progress-bar">
                        <div class="progress {progress_color}" style="width:{progress_percent:.2f}%">{progress_percent:.1f}%</div>
                    </div>
                </td>
            </tr>
            """
        bulk_summary_table = f"<table>{bulk_summary_rows}</table>"

        # Create Yearly Sections
        yearly_sections = ""
        for year in range(self.start_year, self.end_year + 1):
            yearly_sections += f'<div id="{year}" class="year-section"><h2>{year}</h2>'

            # Monthly tables
            for month in range(1, 13):
                month_name = calendar.month_name[month]
                yearly_sections += f'<table><caption>{month_name} {year}</caption>'
                yearly_sections += "<tr><th>Date</th><th>Serial No.</th><th>Date of Receipt</th><th>From Whom</th><th>Intentions</th><th>Remarks</th></tr>"

                days_in_month = calendar.monthrange(year, month)[1]
                for day in range(1, days_in_month + 1):
                    current_date = datetime.date(year, month, day)
                    entry = self.diary.get(current_date)

                    if entry:
                        type_class = f"type-{entry['type'].replace(' ', '-')}"
                        serial = entry.get('serial', '')
                        receipt = entry.get('receipt_date', '')
                        whom = entry.get('from_whom', '')
                        intention = html.escape(entry.get('intention', ''))
                        remarks = html.escape(entry.get('type', ''))

                        yearly_sections += f'<tr class="{type_class}"><td>{day}</td><td>{serial}</td><td>{receipt}</td><td>{whom}</td><td>{intention}</td><td>{remarks}</td></tr>'
                    else:
                        yearly_sections += f'<tr><td>{day}</td><td></td><td></td><td></td><td></td><td></td></tr>'

                yearly_sections += "</table>"

            # Yearly Summary Tables
            yearly_sections += f'<h3>{year} Summary</h3>'
            summary_tables = self._create_yearly_summary_tables(year)
            yearly_sections += summary_tables

            yearly_sections += "</div>"

        # Final Assembly
        html_content = html_template.format(
            start_year=self.start_year,
            end_year=self.end_year,
            nav_links=nav_links,
            bulk_summary_table=bulk_summary_table,
            yearly_sections=yearly_sections
        )

        with open("mass_diary.html", "w", encoding="utf-8") as f:
            f.write(html_content)
        print("Successfully generated mass_diary.html")

    def _create_yearly_summary_tables(self, year):
        """Generates HTML tables for yearly summaries."""
        deceased_rows = ""
        personal_rows = ""

        start_date = datetime.date(year, 1, 1)
        end_date = datetime.date(year, 12, 31)
        delta = datetime.timedelta(days=1)

        current_date = start_date
        while current_date <= end_date:
            entry = self.diary.get(current_date)
            if entry:
                if entry['type'] == 'Deceased':
                    deceased_rows += f"<tr><td>{current_date.strftime(DATE_FORMAT)}</td><td>{html.escape(entry['intention'])}</td></tr>"
                elif entry['type'] in ['Birthday', 'Anniversary', 'Personal']:
                     personal_rows += f"<tr><td>{current_date.strftime(DATE_FORMAT)}</td><td>{html.escape(entry['intention'])}</td><td>{entry['type']}</td></tr>"
            current_date += delta

        deceased_table = f"<h4>Deceased Masses Celebrated in {year}</h4><table><tr><th>Date</th><th>Intention</th></tr>{deceased_rows}</table>"
        personal_table = f"<h4>Personal Intentions Celebrated in {year}</h4><table><tr><th>Date</th><th>Intention</th><th>Type</th></tr>{personal_rows}</table>"

        return deceased_table + personal_table

if __name__ == "__main__":
    generator = MassDiaryGenerator(start_year=START_YEAR, end_year=END_YEAR)
    generator.generate_full_diary()
    generator.render_html()

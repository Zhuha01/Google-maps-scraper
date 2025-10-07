import pandas as pd
from load_django import *
from parser_app.models import Place_Engineer, Zip_Engineer

from fetch_db_crm import fetch_all_countries, fetch_all_states, fetch_all_cities, fetch_all_categories

ISO_TO_STATE = {
    "AL": "Alabama", "AK": "Alaska", "AZ": "Arizona", "AR": "Arkansas", "CA": "California",
    "CO": "Colorado", "CT": "Connecticut", "DE": "Delaware", "FL": "Florida", "GA": "Georgia",
    "HI": "Hawaii", "ID": "Idaho", "IL": "Illinois", "IN": "Indiana", "IA": "Iowa", "KS": "Kansas",
    "KY": "Kentucky", "LA": "Louisiana", "ME": "Maine", "MD": "Maryland", "MA": "Massachusetts",
    "MI": "Michigan", "MN": "Minnesota", "MS": "Mississippi", "MO": "Missouri", "MT": "Montana",
    "NE": "Nebraska", "NV": "Nevada", "NH": "New Hampshire", "NJ": "New Jersey", "NM": "New Mexico",
    "NY": "New York", "NC": "North Carolina", "ND": "North Dakota", "OH": "Ohio", "OK": "Oklahoma",
    "OR": "Oregon", "PA": "Pennsylvania", "RI": "Rhode Island", "SC": "South Carolina",
    "SD": "South Dakota", "TN": "Tennessee", "TX": "Texas", "UT": "Utah", "VT": "Vermont",
    "VA": "Virginia", "WA": "Washington", "WV": "West Virginia", "WI": "Wisconsin", "WY": "Wyoming"
}

def export_places_to_xlsx(start_num:int, end_num:int, file_name:str="places_export") -> None:
    category_dict = fetch_all_categories()
    states_dict = fetch_all_states()
    cities_dict = fetch_all_cities()

    places = Place_Engineer.objects.filter(full_address__isnull=False)[start_num:end_num]

    category_lookup = {category['name']: category['id'] for category in category_dict}
    states_lookup = {state['id']: state['full_name'] for state in states_dict}

    location_lookup = {}

    for city in cities_dict:
        if city['full_name'] not in location_lookup:
            location_lookup[city['full_name']] = []
        location_lookup[city['full_name']].append({states_lookup[city['state_id']]: city['id']})

    data = []
    for place in places:
        if len(place.full_address.split(',')) == 4:
            try:
                row = {}
                row['category'] = category_lookup[place.category]
                row['name'] = place.name
                row['rating'] = place.rating
                row['num_reviews'] = place.num_reviews
                row['reviews_list'] = place.reviews_list
                row['about'] = place.about

                splited_address = place.full_address.split(',')
                dict_city = splited_address[-3].strip()
                dict_state = ISO_TO_STATE[splited_address[-2].split()[0]]

                main_city = 0
                for city in location_lookup[dict_city]:
                    if dict_state in city:
                        main_city = city[dict_state]
                        break
                if not main_city: continue
                
                row['city'] = main_city

                row['full_address'] = place.full_address

                row['address'] = place.address
                row['located_in'] = place.located_in
                row['postcode'] = place.zip_code
                row['lat'] = place.lat
                row['lng'] = place.lng
                row['place_type'] = place.place_type
                row['open_hours'] = place.open_hours
                row['open_24_7'] = place.open_24_7
                row['phone'] = place.phone
                row['email'] = place.email
                row['website'] = place.website
                row['facebook'] = place.facebook
                row['instagram'] = place.instagram
                row['linkedin'] = place.linkedin
                row['youtube'] = place.youtube
                row['twitter'] = place.twitter
                row['link'] = place.link

                data.append(row)
            except KeyError as ke:
                print(f"Key_Error: {ke}")
                continue
            except Exception as ex:
                print(ex)
                exit(0)
    
    df = pd.DataFrame(data)
    
    count_items = len(data)
    output_file = f"{file_name}_{count_items}.xlsx"

    df.to_excel(output_file, index=False, engine="openpyxl")
    print(f"Файл сохранён: {output_file}")

def export_cities_to_xlsx(file_name:str="usa_cities") -> None:
    states_dict = fetch_all_states()
    output_file=f"{file_name}.xlsx"

    places = Zip_Engineer.objects.values('city', 'state').distinct()
    states_lookup = {state['iso_code_2']: [state['id'],state['country_id']] for state in states_dict}

    data = []
    for place in places:
        try:
            row = {}
            row['full_name'] = place['city']
            row['state'] = states_lookup[place['state']][0]
            row['country'] = states_lookup[place['state']][1]

            data.append(row)
        except KeyError as ke:
            print(f"Error: {ke}")
            continue
    
    df = pd.DataFrame(data)
    
    df.to_excel(output_file, index=False, engine="openpyxl")
    print(f"Файл сохранён: {output_file}")

if __name__ == "__main__":
    export_places_to_xlsx(0, 6000, "Engineer_export")
    export_places_to_xlsx(6000, 11000, "Engineer_export")
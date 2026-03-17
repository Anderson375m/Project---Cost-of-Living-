import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()

# ---------- CONEXÃO ----------
conn = psycopg2.connect(
    host=os.getenv("DB_HOST"),
    dbname=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD")
)
cur = conn.cursor()

# ---------- 1. CIDADE -> ESTADO ----------
city_to_state = {
    "Recife": "Pernambuco",
    "São Paulo": "São Paulo",
    "Rio de Janeiro": "Rio de Janeiro",
    "Salvador": "Bahia",
    "Belo Horizonte": "Minas Gerais",
    "Porto Alegre": "Rio Grande do Sul",
    "Curitiba": "Paraná",
    "Florianópolis": "Santa Catarina",
    "Manaus": "Amazonas",
    "Belém": "Pará",
    "Goiânia": "Goiás",
    "Cuiabá": "Mato Grosso",
    "Campo Grande": "Mato Grosso do Sul",
    "Brasilia": "Distrito Federal",
    "Boa Vista": "Roraima",
    "Macapá": "Amapá",
    "São Luís": "Maranhão",
    "Teresina": "Piauí",
    "Natal": "Rio Grande do Norte",
    "João Pessoa": "Paraíba",
    "Maceió": "Alagoas",
    "Aracaju": "Sergipe",
    "Porto Velho": "Rondônia",
    "Palmas": "Tocantins",
    "Vitoria": "Espírito Santo",
    "Rio Branco": "Acre",
    "Fortaleza": "Ceará"
}

# ---------- 2. ESTADO -> REGIÃO ----------
state_to_region = {

    # -------- NORTE --------
    "Acre": "Norte",
    "Amapá": "Norte",
    "Amazonas": "Norte",
    "Pará": "Norte",
    "Rondônia": "Norte",
    "Roraima": "Norte",
    "Tocantins": "Norte",

    # -------- NORDESTE --------
    "Alagoas": "Nordeste",
    "Bahia": "Nordeste",
    "Ceará": "Nordeste",
    "Maranhão": "Nordeste",
    "Paraíba": "Nordeste",
    "Pernambuco": "Nordeste",
    "Piauí": "Nordeste",
    "Rio Grande do Norte": "Nordeste",
    "Sergipe": "Nordeste",

    # -------- CENTRO-OESTE --------
    "Distrito Federal": "Centro-Oeste",
    "Goiás": "Centro-Oeste",
    "Mato Grosso": "Centro-Oeste",
    "Mato Grosso do Sul": "Centro-Oeste",

    # -------- SUDESTE --------
    "Espírito Santo": "Sudeste",
    "Minas Gerais": "Sudeste",
    "Rio de Janeiro": "Sudeste",
    "São Paulo": "Sudeste",

    # -------- SUL --------
    "Paraná": "Sul",
    "Rio Grande do Sul": "Sul",
    "Santa Catarina": "Sul"
}

# ---------- 3. SEGMENTAÇÃO ----------

segment_map = {

    # ---------- ALIMENTAÇÃO (RESTAURANTE) ----------
    "Meal in Inexpensive Restaurant": "Alimentação (Restaurante)",
    "Meal for 2 People, Mid-range Restaurant, Three-course": "Alimentação (Restaurante)",
    "Cappuccino": "Alimentação (Restaurante)",
    "Bottle of Wine, Mid-Range Price": "Alimentação (Restaurante)",
    "McMeal at McDonalds or Alternative Combo Meal": "Alimentação (Restaurante)",

    # ---------- ALIMENTAÇÃO (SUPERMERCADO) ----------
    "Eggs, 12 pack": "Alimentação (Supermercado)",
    "Lettuce, 1 head": "Alimentação (Supermercado)",
    "Oranges, 1 kg": "Alimentação (Supermercado)",
    "Banana, 1 kg": "Alimentação (Supermercado)",
    "Coca-Cola, 0.33 liter Bottle": "Alimentação (Supermercado)",
    "Water, 1.5 liter Bottle": "Alimentação (Supermercado)",
    "Local Cheese, 1 kg": "Alimentação (Supermercado)",
    "Beef Round or Equivalent Back Leg Red Meat, 1 kg": "Alimentação (Supermercado)",
    "Tomato, 1 kg": "Alimentação (Supermercado)",
    "Milk, Regular,1 liter": "Alimentação (Supermercado)",
    "Chicken Breasts, Boneless and Skinless, 1 kg": "Alimentação (Supermercado)",
    "Onion, 1 kg": "Alimentação (Supermercado)",
    "Water, 0.33 liter Bottle": "Alimentação (Supermercado)",
    "White Rice, 1 kg": "Alimentação (Supermercado)",
    "Potato, 1 kg": "Alimentação (Supermercado)",
    "Loaf of Fresh White Bread, 0.5 kg": "Alimentação (Supermercado)",
    "Apples, 1 kg": "Alimentação (Supermercado)",

    # ---------- AUTOMÓVEL ----------
    "Volkswagen Golf 1.4 90 KW Trendline (Or Equivalent New Car)": "Automovel",
    "Gasoline, 1 liter": "Man Automovel",

    # ---------- EDUCAÇÃO ----------
    "Pair of Leather Business Shoes": "Educação Infantil",
    "Private Preschool or Kindergarten, Monthly for 1 Child": "Educação Infantil",
    "International Primary School, Yearly for 1 Child": "Educação Infantil",

    # ---------- MORADIA ----------
    "Price per square meter to Buy Apartment Outside of City Center": "Moradia",
    "Three bedroom apartment in city centre": "Moradia",
    "Three bedroom apartment outside of city centre": "Moradia",
    "Basic utilities for 85 square meter Apartment including Electricity, Heating or Cooling, Water and Garbage": "Moradia",
    "Price per square meter to Buy Apartment in City Center": "Moradia",
    "Mortgage Interest Rate in Percentages for 20 Years Fixed-Rate, Yearly, Fixed-Rate": "Moradia",
    "One bedroom apartment in city centre": "Moradia",
    "One bedroom apartment outside of city centre": "Moradia",

    # ---------- TRANSPORTE ----------
    "One-way Ticket, Local Transport": "Transporte",
    "Monthly Pass, Regular Price": "Transporte",
    "Taxi, price for 1 km, Normal Tariff": "Transporte",
    "Taxi, price for 1 hour Waiting, Normal Tariff": "Transporte",
    "Taxi Start, Normal Tariff": "Transporte",

    # ---------- RENDA ----------
    "Average Monthly Net Salary, After Tax": "Renda mensal",

    # ---------- TELECOM ----------
    "Internet, 60 Mbps or More, Unlimited Data, Cable/ADSL": "Telecom",
    "Prepaid Mobile Tariff Local, price per 1 min, No Discounts or Plans": "Telecom",

    # ---------- VESTUÁRIO ----------
    "Summer Dress in a Chain Store Like George, H&M, Zara, etc.": "Vestuário",
    "Pair of Jeans in a Chain Store Like George, H&M, Zara, etc.": "Vestuário",

    # ---------- LAZER ----------
    "Fitness Club, Monthly Fee for 1 Adult": "Lazer",
    "Cinema ticket, 1 Seat": "Lazer",
    "Domestic Beer, 0.5 liter Bottle": "Lazer",
    "Pack of Cigarettes": "Lazer",
    "Pair of Running Shoes, Mid-Range Price": "Lazer",
    "Tennis Court Rent, 1 Hour on Weekend": "Lazer",
    "Domestic Beer, 0.5 liter Draught": "Lazer",
    "Imported Beer, 0.33 liter Bottle": "Lazer",
}

def classify_segment(item_name):
    return segment_map.get(item_name, "Outros")
    
    # ---------- 4. FATOR DE CONSUMO POR PESSOA ----------

consumption_factor_map = {

    "Eggs, 12 pack": 1,
    "Price per square meter to Buy Apartment Outside of City Center": 1,
    "Bottle of Wine, Mid-Range Price": 1,
    "Three bedroom apartment in city centre": 0.33,
    "Taxi, price for 1 km, Normal Tariff": 1,
    "Lettuce, 1 head": 1,
    "Three bedroom apartment outside of city centre": 0.33,
    "Domestic Beer, 0.5 liter Bottle": 1,
    "Oranges, 1 kg": 1,
    "Meal for 2 People, Mid-range Restaurant, Three-course": 0.5,
    "Banana, 1 kg": 1,
    "Coca-Cola, 0.33 liter Bottle": 1,
    "Monthly Pass, Regular Price": 1,
    "Water, 1.5 liter Bottle": 1,
    "Pair of Leather Business Shoes": 1,
    "Private Preschool or Kindergarten, Monthly for 1 Child": 1,
    "International Primary School, Yearly for 1 Child": 1,
    "Prepaid Mobile Tariff Local, price per 1 min, No Discounts or Plans": 1,
    "Local Cheese, 1 kg": 1,
    "Basic utilities for 85 square meter Apartment including Electricity, Heating or Cooling, Water and Garbage": 0.5,
    "Pack of Cigarettes": 1,
    "Pair of Running Shoes, Mid-Range Price": 1,
    "McMeal at McDonalds or Alternative Combo Meal": 1,
    "Cinema ticket, 1 Seat": 1,
    "Price per square meter to Buy Apartment in City Center": 1,
    "Tennis Court Rent, 1 Hour on Weekend": 1,
    "Fitness Club, Monthly Fee for 1 Adult": 1,
    "Internet, 60 Mbps or More, Unlimited Data, Cable/ADSL": 1,
    "Meal in Inexpensive Restaurant": 1,
    "Domestic Beer, 0.5 liter Draught": 1,
    "Beef Round or Equivalent Back Leg Red Meat, 1 kg": 1,
    "Tomato, 1 kg": 1,
    "Mortgage Interest Rate in Percentages for 20 Years Fixed-Rate, Yearly, Fixed-Rate": 1,
    "Average Monthly Net Salary, After Tax": 1,
    "Milk, Regular,1 liter": 1,
    "Chicken Breasts, Boneless and Skinless, 1 kg": 1,
    "One bedroom apartment in city centre": 1,
    "Onion, 1 kg": 1,
    "Gasoline, 1 liter": 1,
    "One bedroom apartment outside of city centre": 1,
    "Water, 0.33 liter Bottle": 1,
    "Taxi, price for 1 hour Waiting, Normal Tariff": 1,
    "Imported Beer, 0.33 liter Bottle": 1,
    "Summer Dress in a Chain Store Like George, H&M, Zara, etc.": 1,
    "Taxi Start, Normal Tariff": 1,
    "Cappuccino": 1,
    "One-way Ticket, Local Transport": 1,
    "White Rice, 1 kg": 1,
    "Volkswagen Golf 1.4 90 KW Trendline (Or Equivalent New Car)": 1,
    "Pair of Jeans in a Chain Store Like George, H&M, Zara, etc.": 1,
    "Potato, 1 kg": 1,
    "Loaf of Fresh White Bread, 0.5 kg": 1,
    "Apples, 1 kg": 1,
}

def get_consumption_factor(item_name):
    return consumption_factor_map.get(item_name, 1)

    # ---------- 5. Bandeiras dos Estados ----------

states_flags_map = {

    "Acre": "https://raw.githubusercontent.com/Anderson375m/bandeiras-estados-brasil/main/images/Bandeira%20do%20Acre.png",
    "Alagoas": "https://raw.githubusercontent.com/Anderson375m/bandeiras-estados-brasil/main/images/Bandeira%20de%20Alagoas.png",
    "Amapá": "https://raw.githubusercontent.com/Anderson375m/bandeiras-estados-brasil/main/images/Bandeira%20do%20Amapa.png",
    "Amazonas": "https://raw.githubusercontent.com/Anderson375m/bandeiras-estados-brasil/main/images/Bandeira%20do%20Amazonas.png",
    "Bahia": "https://raw.githubusercontent.com/Anderson375m/bandeiras-estados-brasil/main/images/Bandeira%20da%20Bahia.png",
    "Ceará": "https://raw.githubusercontent.com/Anderson375m/bandeiras-estados-brasil/main/images/Bandeira%20do%20Ceara.png",
    "Distrito Federal": "https://raw.githubusercontent.com/Anderson375m/bandeiras-estados-brasil/main/images/Bandeira%20do%20Distrito%20Federal.png",
    "Espírito Santo": "https://raw.githubusercontent.com/Anderson375m/bandeiras-estados-brasil/main/images/Bandeira%20do%20Espirito%20Santo.png",
    "Goiás": "https://raw.githubusercontent.com/Anderson375m/bandeiras-estados-brasil/main/images/Bandeira%20de%20Goias.png",
    "Maranhão": "https://raw.githubusercontent.com/Anderson375m/bandeiras-estados-brasil/main/images/Bandeira%20do%20Maranhao.png",
    "Mato Grosso": "https://raw.githubusercontent.com/Anderson375m/bandeiras-estados-brasil/main/images/Bandeira%20de%20Mato%20Grosso.png",
    "Mato Grosso do Sul": "https://raw.githubusercontent.com/Anderson375m/bandeiras-estados-brasil/main/images/Bandeira%20de%20Mato%20Grosso%20do%20Sul.png",
    "Minas Gerais": "https://raw.githubusercontent.com/Anderson375m/bandeiras-estados-brasil/main/images/Bandeira%20de%20Minas%20Gerais.png",
    "Pará": "https://raw.githubusercontent.com/Anderson375m/bandeiras-estados-brasil/main/images/Bandeira%20do%20Para.png",
    "Paraíba": "https://raw.githubusercontent.com/Anderson375m/bandeiras-estados-brasil/main/images/Bandeira%20da%20Paraiba.png",
    "Paraná": "https://raw.githubusercontent.com/Anderson375m/bandeiras-estados-brasil/main/images/Bandeira%20do%20Parana.png",
    "Pernambuco": "https://raw.githubusercontent.com/Anderson375m/bandeiras-estados-brasil/main/images/Bandeira%20de%20Pernambuco.png",
    "Piauí": "https://raw.githubusercontent.com/Anderson375m/bandeiras-estados-brasil/main/images/Bandeira%20do%20Piaui.png",
    "Rio de Janeiro": "https://raw.githubusercontent.com/Anderson375m/bandeiras-estados-brasil/main/images/Bandeira%20do%20Rio%20de%20Janeiro.png",
    "Rio Grande do Norte": "https://raw.githubusercontent.com/Anderson375m/bandeiras-estados-brasil/main/images/Bandeira%20do%20Rio%20Grande%20do%20Norte.png",
    "Rio Grande do Sul": "https://raw.githubusercontent.com/Anderson375m/bandeiras-estados-brasil/main/images/Bandeira%20do%20Rio%20Grande%20do%20Sul.png",
    "Rondônia": "https://raw.githubusercontent.com/Anderson375m/bandeiras-estados-brasil/main/images/Bandeira%20de%20Rondonia.png",
    "Roraima": "https://raw.githubusercontent.com/Anderson375m/bandeiras-estados-brasil/main/images/Bandeira%20de%20Roraima.png",
    "Santa Catarina": "https://raw.githubusercontent.com/Anderson375m/bandeiras-estados-brasil/main/images/Bandeira%20de%20Santa%20Catarina.png",
    "São Paulo": "https://raw.githubusercontent.com/Anderson375m/bandeiras-estados-brasil/main/images/Bandeira%20de%20Sao%20Paulo.png",
    "Sergipe": "https://raw.githubusercontent.com/Anderson375m/bandeiras-estados-brasil/main/images/Bandeira%20de%20Sergipe.png",
    "Tocantins": "https://raw.githubusercontent.com/Anderson375m/bandeiras-estados-brasil/main/images/Bandeira%20do%20Tocantins.png",
}

def get_states_flags(state_name):
    return states_flags_map.get(state_name, "N/A")

# ---------- 6. BUSCAR DADOS EXISTENTES ----------
cur.execute("""
    SELECT city_id, city_name, item_name, state_name
    FROM city_costs
""")

rows = cur.fetchall()

updated_rows = 0

# ---------- 7. ATUALIZAR REGISTROS ----------
for city_id, city_name, item_name, state_name in rows:

    state = city_to_state.get(city_name, "Não definido")
    region = state_to_region.get(state, "Não definido")
    segment = classify_segment(item_name)
    consumption_factor = get_consumption_factor(item_name)
    states_flags = get_states_flags(state_name)
    cur.execute("""
        UPDATE city_costs
        SET state_name = %s,
            region_name = %s,
            service_segment = %s,
            consumption_factor = %s,
            cost_per_person = price * consumption_factor,
            states_flags = %s
        WHERE city_id = %s
        AND item_name = %s
    """, (state, region, segment, consumption_factor, states_flags, city_id, item_name))

conn.commit()
cur.close()
conn.close()

print("Modelagem aplicada com sucesso!")
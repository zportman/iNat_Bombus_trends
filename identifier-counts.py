from pyinaturalist import *



species = '198857' #ashtoni
species = '82371' #occidentalis
species = '541839' #flavidus
species = '271451' #crotchii


species = '128670' #vagans

species = '127812' #all Hylaeus

species = '308937' #fraternus
species = '143036' #insularis

species = '155085' #perplexus
species = '567666' #Melissodes bimaculatus
species = '127905' #ternarius
species = '56887' #pensylvanicus

species = '118970' #impatiens
species = '144011' #rufocinctus
species = '198856' #auricomus
species = '121517' #terricola
species = '52774' #fervidus
species = '51110'#Xylocopa virginica
species = '143854' #borealis
species = '52779' #bimaculatus
species = '120215' #griseocollis
species = '198859' #citrinus
species = '121519' #affinis
species = '52775' # ALL BOMBUS


response = get_observations(
    taxon_id=species,  # Example: Vespa crabro (European hornet)
    d1='2020-01-01',  # Observed on or after this date
    d2='2025-12-31',  # Observed on or before this date
    created_d2="2026-07-09",
    place_id=[38, 32, 24, 35],
    verifiable=True,
    geoprivacy=["open", "obscured"],
    count_only=True,  # Shortcut for per_page=0; returns only metadata/count
)

count = response["total_results"]
print(f"Total observations: {count}")

#all users
response = get_identifications(
    #user_login='zportman',  # or user_id=12345
    taxon_id=species,         # taxon ID, can be genus
    rank='species',
    observed_d1='2020-01-01',       # Observed on or after Jan 1, 2020
    observed_d2='2025-12-31',       # Observed on or before Dec 31, 2025    
    current=True,           # Only count active/non-withdrawn IDs
    place_id=[38, 32, 24, 35],
    verifiable=True,
    
    #own_observation=False,  # false means only IDs made for others
    per_page=0              # Only fetch the count, not the records
)

total_ids = response['total_results']
print(f"Total identifications (including self identifications): {total_ids}")


#just the authors identifications
identifiers = ['zportman', 'neylon', 'johnascher', 'bdagley', 'xianzx', 'kyleprice1', 'gamelaner']
response = get_identifications(
    user_id= identifiers,
    taxon_id=species,         # taxon ID, can be genus
    rank='species',
    observed_d1='2020-01-01',       # Observed on or after Jan 1, 2020
    observed_d2='2025-12-31',       # Observed on or before Dec 31, 2025    
    current=True,           # Only count active/non-withdrawn IDs
    place_id=[38, 32, 24, 35],
    verifiable=True,
    
    #own_observation=False,  # false means only IDs made for others
    per_page=0              # Only fetch the count, not the records
)

author_ids = response['total_results']
print(f"Total author identifications (including self identifications): {author_ids}")
print ("difference", total_ids - author_ids)


#all users
response = get_identifications(
    #user_login='zportman',  # or user_id=12345
    taxon_id=species,         # taxon ID, can be genus
    rank='species',
    observed_d1='2020-01-01',       # Observed on or after Jan 1, 2020
    observed_d2='2025-12-31',       # Observed on or before Dec 31, 2025    
    current=True,           # Only count active/non-withdrawn IDs
    place_id=[38, 32, 24, 35],
    verifiable=True,
    
    own_observation=False,  # false means only IDs made for others
    per_page=0              # Only fetch the count, not the records
)

total_ids = response['total_results']
print(f"Total identifications (NOT including self identifications): {total_ids}")


#just the authors identifications
identifiers = ['zportman', 'neylon', 'johnascher', 'bdagley', 'xianzx', 'kyleprice1', 'gamelaner']
response = get_identifications(
    user_id= identifiers,
    taxon_id=species,         # taxon ID, can be genus
    rank='species',
    observed_d1='2020-01-01',       # Observed on or after Jan 1, 2020
    observed_d2='2025-12-31',       # Observed on or before Dec 31, 2025    
    current=True,           # Only count active/non-withdrawn IDs
    place_id=[38, 32, 24, 35],
    verifiable=True,
    
    own_observation=False,  # false means only IDs made for others
    per_page=0              # Only fetch the count, not the records
)

author_ids = response['total_results']
print(f"Total author identifications (NOT including self identifications): {author_ids}")
print ("difference", total_ids - author_ids)


#all users
response = get_identifications(
    #user_login='zportman',  # or user_id=12345
    taxon_id=species,         # taxon ID, can be genus
    #rank='species',
    observed_d1='2020-01-01',       # Observed on or after Jan 1, 2020
    observed_d2='2025-12-31',       # Observed on or before Dec 31, 2025    
    current=True,           # Only count active/non-withdrawn IDs
    place_id=[38, 32, 24, 35],
    verifiable=True,
    
    own_observation=False,  # false means only IDs made for others
    #d2='2026-07-09',
    per_page=0              # Only fetch the count, not the records
)

total_ids = response['total_results']
print(f"Total identifications (NOT including self identifications): {total_ids}")


#just the authors identifications
identifiers = ['zportman', 'neylon', 'johnascher', 'bdagley', 'xianzx', 'kyleprice1', 'gamelaner']
response = get_identifications(
    user_id= identifiers,
    taxon_id=species,         # taxon ID, can be genus
    #rank='species',
    observed_d1='2020-01-01',       # Observed on or after Jan 1, 2020
    observed_d2='2025-12-31',       # Observed on or before Dec 31, 2025    
    current=True,           # Only count active/non-withdrawn IDs
    place_id=[38, 32, 24, 35],
    own_observation=False,  # false means only IDs made for others
    #d2='2026-07-09',
    verifiable=True,
    
    per_page=0              # Only fetch the count, not the records
)
author_ids = response['total_results']
print(f"Total author identifications (all IDs, including genus level, NOT including self identifications): {author_ids}")
print ("difference", total_ids - author_ids)


"""
If we want to use the cutoff date, we need to hack it a bit
cutoff = datetime.fromisoformat('2026-07-09T00:00:00+00:00')
valid_count = 0

for ident in response['results']:
    created_at = ident.get('observation', {}).get('created_at')
    if created_at and datetime.fromisoformat(created_at) < cutoff:
        valid_count += 1
print(f"Total valid identifications: {len(valid_ids)}")

"""

#https://www.inaturalist.org/observations?d1=2026-01-01&place_id=38,32,24,35&subview=map&taxon_id=52775&view=identifiers
#https://www.inaturalist.org/observations?d1=2020-01-01&d2=2025-12-01&place_id=38,32,24,35&subview=map&taxon_id=52775&view=identifiers 




#all users
response = get_identifications(
    #user_login='zportman',  # or user_id=12345
    taxon_id=species,         # taxon ID, can be genus
    #rank='species',
    observed_d1='2020-01-01',       # Observed on or after Jan 1, 2020
    observed_d2='2025-12-31',       # Observed on or before Dec 31, 2025    
    current=True,           # Only count active/non-withdrawn IDs
    place_id=[38, 32, 24, 35],
    verifiable=True,
    
    own_observation=False,  # false means only IDs made for others
    #d2='2026-07-09',
    per_page=0              # Only fetch the count, not the records
)

total_ids = response['total_results']
print(f"Total identifications (NOT including self identifications): {total_ids}")


#just the authors identifications
identifiers = ['zportman', 'neylon', 'johnascher', 'bdagley', 'xianzx', 'kyleprice1', 'gamelaner']
response = get_identifications(
    user_id= identifiers,
    taxon_id=species,         # taxon ID, can be genus
    #rank='species',
    observed_d1='2020-01-01',       # Observed on or after Jan 1, 2020
    observed_d2='2025-12-31',       # Observed on or before Dec 31, 2025    
    current=True,           # Only count active/non-withdrawn IDs
    place_id=[38, 32, 24, 35],
    own_observation=False,  # false means only IDs made for others
    #d2='2026-07-09',
    verifiable=True,
    
    per_page=0              # Only fetch the count, not the records
)
author_ids = response['total_results']
print(f"Total author identifications (all IDs, including genus level, NOT including self identifications): {author_ids}")
print ("difference", total_ids - author_ids)




#all users for entire US
response = get_identifications(
    #user_login='zportman',  # or user_id=12345
    taxon_id=species,         # taxon ID, can be genus
    #rank='species',
    observed_d1='2020-01-01',       # Observed on or after Jan 1, 2020
    observed_d2='2025-12-31',       # Observed on or before Dec 31, 2025     
    current=True,           # Only count active/non-withdrawn IDs
    place_id=[1, 6712],
    verifiable=True,
    
    own_observation=False,  # false means only IDs made for others
    #d2='2026-07-09',
    per_page=0              # Only fetch the count, not the records
)

total_ids = response['total_results']
print(f"Total identifications for US and canada (NOT including self identifications): {total_ids}")


#just the authors identifications US
identifiers = ['zportman', 'neylon', 'johnascher', 'bdagley', 'xianzx', 'kyleprice1', 'gamelaner']
response = get_identifications(
    user_id= identifiers,
    taxon_id=species,         # taxon ID, can be genus
    #rank='species',
    observed_d1='2020-01-01',       # Observed on or after Jan 1, 2020
    observed_d2='2025-12-31',       # Observed on or before Dec 31, 2025    
    current=True,           # Only count active/non-withdrawn IDs
    place_id=[1, 6712],
    own_observation=False,  # false means only IDs made for others
    #d2='2026-07-09',
    verifiable=True,
    
    per_page=0              # Only fetch the count, not the records
)
author_ids = response['total_results']
print(f"Total author identifications for entire US and canada (all IDs, including genus level, NOT including self identifications): {author_ids}")
print ("difference", total_ids - author_ids)

response = get_observations(
    taxon_id=species,  # Example: Vespa crabro (European hornet)
    d1='2020-01-01',  # Observed on or after this date
    d2='2025-12-31',  # Observed on or before this date
    created_d2="2026-07-09",
    place_id=[1, 6712],
    verifiable=True,
    geoprivacy=["open", "obscured"],
    count_only=True,  # Shortcut for per_page=0; returns only metadata/count
)

count = response["total_results"]
print(f"Total observations us and canada: {count}")

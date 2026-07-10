"""
A script to look at iNaturalist data

Goals:
1. Count up gridcells of affinis (and I guess other species to compare and graph that by year
2. Also get number unique observors and average number of observations per person
3. Maybe rewrite the bumble cumulative using the cycle-through-each-observation method

fuuuuck I dunno i fyou can do a cycle method with this BS JSON crap
might be easier to just calcuate every possib gridcell and loop through those and count the number of observation in each gridcell per year. 
so every state, gridcell, year combo, blarf
oh -- or can just simplify by specifying fields :)
"""

"""
download data as an export from iNat
currently looking at all verifiable observations
currently just doing research grade....
Make sure to do either exlude observations with too much uncertainy or select "Acc. below or unknown" below 50000, which loses like 300 bombus obervations
Also check download county name, state name, genus name, species name
"""



#from pyinaturalist import *
import matplotlib.pyplot as plt
import datetime as dt
import pandas as pd
import numpy as np
import csv 
import math
pd.set_option('display.max_columns', None)  

#remove top and right borders for all plots
plt.rcParams['axes.spines.right'] = False
plt.rcParams['axes.spines.top'] = False

states = ["Minnesota","Wisconsin", "Iowa", "Illinois", ]
years = [2020, 2021, 2022, 2023, 2024, 2025]


def get_top_observers(data, state, year):
    #todo -- get top observers, maybe above a certain cutoff
    #want to use to also see what percent of observations are from a super user in a given year
    state_bees = data[data.place_state_name ==state] #filter by state
    state_bees_year = state_bees[state_bees['observed_on'].dt.year == year] #filter by year   
    observers = state_bees_year['user_login'].value_counts() #get value counts of observers
    
    #print ("OBSERVERS", observers)
    
    #then want to do, if  exlude observer above 50, print their name, number of obs, and percent of obs from that state and year
    observers = observers[observers >= 30]
    #observers = observers[observers >= len(state_bees_year)/10] #greater than 10 percent doesn't make sense since iowa so low and we're looking at many bees from 1 site
    
    output = []
    for observer, count in observers.items():
        print ("top obs:", state, year, observer, count, round(count/len(state_bees_year)*100, 2))
        output += [observer]
        
    #also return a list of top observers, list of username strings
    print ("OUTPUT", output)
    return output
    



def get_observers_state_year(data, state, year):
    get_top_observers(data, state, year)
    """Given a state and a year, returns the array for all the counts of observers"""
    state_bees = data[data.place_state_name ==state] #filter by state
    state_bees_year = state_bees[state_bees['observed_on'].dt.year == year] #filter by year   
    observers = state_bees_year['user_login'].value_counts() #get value counts of observers
    
    #print some stats
    print ("obs stats:", state, year, len(observers), sum(observers)/len(observers))
    
    #return just the array of counts
    return observers.values

#allbees = pd.read_csv("affinis-16-nov-2024.csv", sep=',', on_bad_lines = "skip", index_col=False, dtype='unicode')
#allbees = pd.read_csv("affinis-26-mar-2025.csv", sep=',', on_bad_lines = "skip", index_col=False, dtype='unicode')
#allbees = pd.read_csv("observations-598205.csv/observations-598205.csv", sep=',', on_bad_lines = "skip", index_col=False, dtype='unicode')
#allbees = pd.read_csv("observations-614815.csv/observations-614815.csv", sep=',', on_bad_lines = "skip", index_col=False, dtype='unicode')
#allbees = pd.read_csv("observations-666682.csv/observations-666682.csv", sep=',', on_bad_lines = "skip", index_col=False, dtype='unicode')
#allbees = pd.read_csv("observations-741456.csv/observations-741456.csv", sep=',', on_bad_lines = "skip", index_col=False, dtype='unicode')
#allbees = pd.read_csv("data-8-Jul-2026/observations-756702-Bombus-affinis-8-Jul-2026.csv", sep=',', on_bad_lines = "skip", index_col=False, dtype='unicode') #just affinis
allbees = pd.read_csv("data-8-Jul-2026/observations-756703-All_Bombus-MN-WI-IA-IL-8-Jul-2026.csv", sep=',', on_bad_lines = "skip", index_col=False, dtype='unicode') #all_bumbles





#convert date to datetime
allbees['observed_on'] = pd.to_datetime(allbees['observed_on'])

#excluded_records = allbees[allbees['geoprivacy'] =="private"]
#excluded_records = excluded_records[excluded_records['scientific_name'] =="Bombus affinis"]
#print ("number of private affinis observations", len(excluded_records))


allbees = allbees[allbees['geoprivacy'] !="private"] #remove all private locations

print("len before 50k", len(allbees))
#also filter out records with geographic uncertainty greater than 50km, or is NA
allbees['positional_accuracy'] = pd.to_numeric(allbees['positional_accuracy'], errors='coerce')
allbees = allbees[(allbees['positional_accuracy'] < 50000) | allbees['positional_accuracy'].isna() ]
print("len after 50k", len(allbees))


###allbees = allbees[allbees['coordinates_obscured'] == "false"] #try doing with only unobscured points just to see what happens

#look at time it takes to post record on iNat - created time minus observed time
allbees['time_diff'] = pd.to_datetime(allbees['created_at']) - pd.to_datetime(allbees['time_observed_at'])
allbees['diff_days'] = allbees['time_diff'].dt.days

ordered_days =  allbees['diff_days'].sort_values()

cumulative_y = np.arange(1, len(allbees) + 1) / len(allbees)
plt.step(ordered_days, cumulative_y, where='post', color='blue', linewidth=2)

min_days = int(np.floor(allbees['diff_days'].min()))
max_days = int(np.ceil(allbees['diff_days'].max()))
print ("min", min_days, "max:", max_days)

day_bins = range(min_days, max_days + 1)
#allbees['diff_days'].plot.hist(bins=day_bins, edgecolor='black')

#probably best to do 1, 10, 100, etc...or break down by months? maybe 1, 5, 10, 30, 60, 100, 200, 500, 1000, 2000, max
#I thin best is 1 day, 7 days, 30 days, 180 days, 365 days, and max. 180 days optional

bee_time_to_submit = []
print ("total number of records", len(allbees))
print ("Number of days below 1", (allbees['diff_days'] < 1).sum(), (allbees['diff_days'] < 1).sum()/len(allbees))
bee_time_to_submit.append(round((allbees['diff_days'] < 1).sum()/len(allbees)*100,1))
print ("Number of days below 7", (allbees['diff_days'] < 7).sum(), (allbees['diff_days'] < 7).sum()/len(allbees))
bee_time_to_submit.append(round((allbees['diff_days'] < 7).sum()/len(allbees)*100, 1))
print ("Number of days below 30", (allbees['diff_days'] < 30).sum(), (allbees['diff_days'] < 30).sum()/len(allbees))
bee_time_to_submit.append(round((allbees['diff_days'] < 30).sum()/len(allbees)*100,1))
print ("Number of days below 180", (allbees['diff_days'] < 180).sum(), (allbees['diff_days'] < 180).sum()/len(allbees))
bee_time_to_submit.append(round((allbees['diff_days'] < 180).sum()/len(allbees)*100,1))
print ("Number of days below 365", (allbees['diff_days'] < 365).sum(), (allbees['diff_days'] < 365).sum()/len(allbees))
bee_time_to_submit.append(round((allbees['diff_days'] < 365).sum()/len(allbees)*100,1))
print ("Number of days below 1000", (allbees['diff_days'] < 1000).sum(), (allbees['diff_days'] < 1000).sum()/len(allbees))
bee_time_to_submit.append(round((allbees['diff_days'] < 1000).sum()/len(allbees)*100, 1))

print ("bee_time_to_submit", bee_time_to_submit)

#ok, so the -1 bees are mostly becaue the users have their timezone set to hawaii time. lol
what_the = allbees[allbees['diff_days'] == -1]
print ("number of records with -1 days", len(what_the))

print(what_the.head())

###print(allbees.head())
print ("number of records:", len(allbees))

###############################################################################################################################################################################################
###############################################################################################################################################################################################
############################################################## affinis filter    ###############################################################################################
###############################################################################################################################################################################################
###############################################################################################################################################################################################


#filter for affinis if looking at all bumbles
allbees = allbees[allbees['scientific_name'] =="Bombus affinis"]

affinis_time_to_submit = []

print ("total number of records", len(allbees))
print ("Number of affinis days below 1", (allbees['diff_days'] < 1).sum(), (allbees['diff_days'] < 1).sum()/len(allbees))
affinis_time_to_submit.append(round((allbees['diff_days'] < 1).sum()/len(allbees)*100,1))
print ("Number of  affinis days below 7", (allbees['diff_days'] < 7).sum(), (allbees['diff_days'] < 7).sum()/len(allbees))
affinis_time_to_submit.append(round((allbees['diff_days'] < 7).sum()/len(allbees)*100,1))
print ("Number of  affinis days below 30", (allbees['diff_days'] < 30).sum(), (allbees['diff_days'] < 30).sum()/len(allbees))
affinis_time_to_submit.append(round((allbees['diff_days'] < 30).sum()/len(allbees)*100,1))
print ("Number of  affinis  days below 180", (allbees['diff_days'] < 180).sum(), (allbees['diff_days'] < 180).sum()/len(allbees))
affinis_time_to_submit.append(round((allbees['diff_days'] < 180).sum()/len(allbees)*100,1))
print ("Number of affinis  days below 365", (allbees['diff_days'] < 365).sum(), (allbees['diff_days'] < 365).sum()/len(allbees))
affinis_time_to_submit.append(round((allbees['diff_days'] < 365).sum()/len(allbees)*100,1))
print ("Number of affinis  days below 1000", (allbees['diff_days'] < 1000).sum(), (allbees['diff_days'] < 1000).sum()/len(allbees))
affinis_time_to_submit.append(round((allbees['diff_days'] < 1000).sum()/len(allbees)*100,1))

print ("affinis_time_to_submit", affinis_time_to_submit)
max_days = int(np.ceil(allbees['diff_days'].max()))
print ("affinis max time", max_days)

with open("time_to_submit.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    
    writer.writerow([1, 7, 30, 180, 365, 1000])  # headers
    writer.writerow(bee_time_to_submit)
    writer.writerow(affinis_time_to_submit)

f.close()


#show counts of open and obscured observtions
#first filter by midwestern pocket tho
midwest_bees = allbees[allbees['place_state_name'].isin(states)]

#also need to filter by year.......
midwest_bees = midwest_bees[midwest_bees['observed_on'].dt.year > 2019]
midwest_bees = midwest_bees[midwest_bees['observed_on'].dt.year < 2026]

geos = midwest_bees.value_counts('geoprivacy')
print ("geoprivacy counts", geos)

geos = midwest_bees.value_counts('coordinates_obscured')
print ("gcoordinates_obscured", geos)

#ok the way inat implements this is super awful, since geoprivacy is blank if open. And the 'taxon_geoprivacy' column is randomly blank. 
#so I guess we will just count obscured using 'coordinates_obscured' which should pull in both user and taxon geoprivacy
open_obs = midwest_bees[midwest_bees['coordinates_obscured'] == "false"]
obscured_obs = midwest_bees[midwest_bees['geoprivacy'] =="obscured"]

print ("Number of open observations:", len(open_obs))
print ("Number of obscured observations:", len(obscured_obs))
print ("Percent obscured:", len(obscured_obs)/(len(open_obs) + len(obscured_obs)))
print ("Number  observations total:", len(open_obs) + len(obscured_obs))


#first doing all observors
#MN_bees = allbees[allbees.place_state_name =="Minnesota"]
allbees_2024 = allbees[allbees['observed_on'].dt.year == 2024]

#get counts of observers:
observers = allbees_2024['user_login'].value_counts()

print ("number of 2024 obs:", len(observers))
print ("just array", observers.values)

all_2020 = allbees[allbees['observed_on'].dt.year == 2020]
all_2020 = all_2020['user_login'].value_counts()
all_2021 = allbees[allbees['observed_on'].dt.year == 2021]
all_2021 = all_2021['user_login'].value_counts()
all_2022 = allbees[allbees['observed_on'].dt.year == 2022]
all_2022 = all_2022['user_login'].value_counts()

all_2023 = allbees[allbees['observed_on'].dt.year == 2023]
all_2023 = all_2023['user_login'].value_counts()

all_2024 = allbees[allbees['observed_on'].dt.year == 2024]
all_2024 = all_2024['user_login'].value_counts()
                   
all_2025 = allbees[allbees['observed_on'].dt.year == 2025]
all_2025 = all_2025['user_login'].value_counts()


fig = plt.figure(figsize =(9, 6))
plt.boxplot([all_2020, all_2021, all_2022, all_2023, all_2024, all_2025])
plt.show()


fig1, ax1 = plt.subplots(nrows=2, ncols=2, figsize=(9, 6))
fig1.tight_layout(pad=2) 
plt.subplots_adjust(hspace=0.3)


#first Minnesota
MN_2020 = get_observers_state_year(allbees, "Minnesota", 2020)
MN_2021 = get_observers_state_year(allbees, "Minnesota", 2021)
MN_2022 = get_observers_state_year(allbees, "Minnesota", 2022)
MN_2023 = get_observers_state_year(allbees, "Minnesota", 2023)
MN_2024 = get_observers_state_year(allbees, "Minnesota", 2024)
MN_2025 = get_observers_state_year(allbees, "Minnesota", 2025)


ax1[0,0].set_title('Minnesota', y=0.95, fontsize=13)
ax1[0,0].boxplot([MN_2020, MN_2021, MN_2022, MN_2023, MN_2024, MN_2025]) 
ax1[0,0].set_xticks([1,2,3,4,5,6], ['2020' , '2021', '2022', '2023', '2024', '2025'], fontsize=11)
#ax1[0,0].set_xticks([1,2,3,4,5], ['2020' + '\n(' + str(len(MN_2020)) + ')', '2021'+ '\n(' + str(len(MN_2021)) + ')', '2022'+ '\n(' + str(len(MN_2022)) + ')', '2023' + '\n(' + str(len(MN_2023)) + ')', '2024'+ '\n(' + str(len(MN_2024)) + ')'])


#set up line for number of total observers
#ax1[0,0].margins(y=0.14) 
ax1[0,0].set_ylim(-8, 90)
ax1[0,0].axhline(0, color='black', linewidth=0.5) #set horizontal line at zero

#add total number of observers...
#labels = [str(len(MN_2020)), str(len(MN_2021)), str(len(MN_2022)), str(len(MN_2023)), str(len(MN_2024)), str(len(MN_2025))]
labels = ["("+ str(len(MN_2020)) + ")", "("+ str(len(MN_2021)) + ")", "("+ str(len(MN_2022)) + ")", "("+ str(len(MN_2023)) + ")", "("+ str(len(MN_2024)) + ")", "("+ str(len(MN_2025)) + ")"]

# Add text above each x-tick
for i, label in enumerate(ax1[0,0].get_xticklabels()):
    x_pos = label.get_position()[0]  # Get x-coordinate from label
    y_pos = ax1[0,0].get_ylim()[0] + (ax1[0,0].get_ylim()[1] - ax1[0,0].get_ylim()[0]) * 0.01 # Adjust y-offset as needed
    
    # Add text slightly above the x-axis, centered on the tick
    #ax1[0,0].text(x_pos, y_pos, f'Above {label.get_text()}', 
    ax1[0,0].text(x_pos, y_pos, labels[i], 
            ha='center', va='bottom', color='black', fontsize=10)


#second Wisconsin
WI_2020 = get_observers_state_year(allbees, "Wisconsin", 2020)
WI_2021 = get_observers_state_year(allbees, "Wisconsin", 2021)
WI_2022 = get_observers_state_year(allbees, "Wisconsin", 2022)
WI_2023 = get_observers_state_year(allbees, "Wisconsin", 2023)
WI_2024 = get_observers_state_year(allbees, "Wisconsin", 2024)
WI_2025 = get_observers_state_year(allbees, "Wisconsin", 2025)


ax1[0,1].set_title('Wisconsin', y=0.95, fontsize=13)
ax1[0,1].boxplot([WI_2020, WI_2021, WI_2022, WI_2023, WI_2024, WI_2025]) 
ax1[0,1].set_xticks([1,2,3,4,5,6], ['2020', '2021', '2022', '2023', '2024', '2025'], fontsize=11)


#set up line for number of total observers
#ax1[0,1].margins(y=0.14) 
ax1[0,1].set_ylim(-8, 90)
ax1[0,1].axhline(0, color='black', linewidth=0.5) #set horizontal line at zero

#add total number of observers...
#labels = [str(len(MN_2020)), str(len(MN_2021)), str(len(MN_2022)), str(len(MN_2023)), str(len(MN_2024)), str(len(MN_2025))]
labels = ["("+ str(len(WI_2020)) + ")", "("+ str(len(WI_2021)) + ")", "("+ str(len(WI_2022)) + ")", "("+ str(len(WI_2023)) + ")", "("+ str(len(WI_2024)) + ")", "("+ str(len(WI_2025)) + ")"]

# Add text above each x-tick
for i, label in enumerate(ax1[0,1].get_xticklabels()):
    x_pos = label.get_position()[0]  # Get x-coordinate from label
    y_pos = ax1[0,1].get_ylim()[0] + (ax1[0,1].get_ylim()[1] - ax1[0,1].get_ylim()[0]) * 0.01 # Adjust y-offset as needed
    
    # Add text slightly above the x-axis, centered on the tick
    #ax1[0,0].text(x_pos, y_pos, f'Above {label.get_text()}', 
    ax1[0,1].text(x_pos, y_pos, labels[i], 
            ha='center', va='bottom', color='black', fontsize=10)




#third Iowa
IA_2020 = get_observers_state_year(allbees, "Iowa", 2020)
IA_2021 = get_observers_state_year(allbees, "Iowa", 2021)
IA_2022 = get_observers_state_year(allbees, "Iowa", 2022)
IA_2023 = get_observers_state_year(allbees, "Iowa", 2023)
IA_2024 = get_observers_state_year(allbees, "Iowa", 2024)
IA_2025 = get_observers_state_year(allbees, "Iowa", 2025)


ax1[1,0].set_title('Iowa', y=0.95, fontsize=13)
ax1[1,0].boxplot([IA_2020, IA_2021, IA_2022, IA_2023, IA_2024, IA_2025]) 
ax1[1,0].set_xticks([1,2,3,4,5,6], ['2020', '2021', '2022', '2023', '2024', '2025'], fontsize=11)


#set up line for number of total observers
#ax1[1,0].margins(y=0.14) 
ax1[1,0].set_ylim(-8, 90)
ax1[1,0].axhline(0, color='black', linewidth=0.5) #set horizontal line at zero

#add total number of observers...
#labels = [str(len(MN_2020)), str(len(MN_2021)), str(len(MN_2022)), str(len(MN_2023)), str(len(MN_2024)), str(len(MN_2025))]
labels = ["("+ str(len(IA_2020)) + ")", "("+ str(len(IA_2021)) + ")", "("+ str(len(IA_2022)) + ")", "("+ str(len(IA_2023)) + ")", "("+ str(len(IA_2024)) + ")", "("+ str(len(IA_2025)) + ")"]

# Add text above each x-tick
for i, label in enumerate(ax1[1,0].get_xticklabels()):
    x_pos = label.get_position()[0]  # Get x-coordinate from label
    y_pos = ax1[1,0].get_ylim()[0] + (ax1[1,0].get_ylim()[1] - ax1[1,0].get_ylim()[0]) * 0.01 # Adjust y-offset as needed
    
    # Add text slightly above the x-axis, centered on the tick
    #ax1[0,0].text(x_pos, y_pos, f'Above {label.get_text()}', 
    ax1[1,0].text(x_pos, y_pos, labels[i], 
            ha='center', va='bottom', color='black', fontsize=10)


#fourth Illinois
IL_2020 = get_observers_state_year(allbees, "Illinois", 2020)
IL_2021 = get_observers_state_year(allbees, "Illinois", 2021)
IL_2022 = get_observers_state_year(allbees, "Illinois", 2022)
IL_2023 = get_observers_state_year(allbees, "Illinois", 2023)
IL_2024 = get_observers_state_year(allbees, "Illinois", 2024)
IL_2025 = get_observers_state_year(allbees, "Illinois", 2025)


ax1[1,1].set_title('Illinois', y=0.95, fontsize=13)
ax1[1,1].boxplot([IL_2020, IL_2021, IL_2022, IL_2023, IL_2024, IL_2025]) 
ax1[1,1].set_xticks([1,2,3,4,5,6], ['2020', '2021', '2022', '2023', '2024', '2025'], fontsize=11)


#set up line for number of total observers
#ax1[1,1].margins(y=0.12) #why does this one need to be less? might need to fiddle with label sizes?
ax1[1,1].set_ylim(-8, 90)
ax1[1,1].axhline(0, color='black', linewidth=0.5) #set horizontal line at zero

#add total number of observers...
#labels = [str(len(MN_2020)), str(len(MN_2021)), str(len(MN_2022)), str(len(MN_2023)), str(len(MN_2024)), str(len(MN_2025))]
labels = ["("+ str(len(IL_2020)) + ")", "("+ str(len(IL_2021)) + ")", "("+ str(len(IL_2022)) + ")", "("+ str(len(IL_2023)) + ")", "("+ str(len(IL_2024)) + ")", "("+ str(len(IL_2025)) + ")"]

# Add text above each x-tick
for i, label in enumerate(ax1[1,1].get_xticklabels()):
    x_pos = label.get_position()[0]  # Get x-coordinate from label
    y_pos = ax1[1,1].get_ylim()[0] + (ax1[1,0].get_ylim()[1] - ax1[1,1].get_ylim()[0]) * 0.01 # Adjust y-offset as needed
    
    # Add text slightly above the x-axis, centered on the tick
    #ax1[0,0].text(x_pos, y_pos, f'Above {label.get_text()}', 
    ax1[1,1].text(x_pos, y_pos, labels[i], 
            ha='center', va='bottom', color='black', fontsize=10)


#here make csv of observer stats
output = [['-']+states]
for year in years:
    averages = [year]
    for state in states:
        observers = get_observers_state_year(allbees, state, year)
        average_bumbles = round(sum(observers)/len(observers),1)
        median_bumbles = np.median(observers)
        #averages += [str(average_bumbles) + ", " + str( median_bumbles)]
        averages += [average_bumbles]        
        #print ("obs stats:", state, year, len(observers), sum(observers)/len(observers))
    output += [averages]
print ("OoooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooooUTPUT", output)

with open('obs_averages.csv', 'w', newline='') as file:
    writer = csv.writer(file)
    # writerows() takes a 2D list and writes all rows at once
    writer.writerows(output)

plt.savefig("observer_per_state.png", dpi=600)

plt.show()

print ("done!")



"""huh, for the gridcells, just make a new column and populate that 
with a string that combines the lat and long rounded down/up to the nearest even first decimal
round lat down
round long up
I think? I dunno what inat does naturally, this garbo site has zero documentation
Or just round both down?I think that is the way to go from what I can tell

So 43.07735499	-89.5520751
would be "43.0,-89.6"

"""

def round_down_to_even_first_decimal(num):
    """take a number, round it down to the even first decimal point"""
    num = float(num)
    num = num * 10 #multiply by 10 to get to first deciumal
    num = num / 2 #dividew by 2 to get the even round up
    num = math.floor(num) #round
    num = num * 2 #multiply by 2 to get back to the non-evens
    num = num / 10 #divide by 10 to get back to 1 decimal
    return num


def get_gridcells_year(data, year):
    """Given a  year, returns the count for each gridcells accross range for that year"""
    data = data[data['observed_on'].dt.year == year]
    data = data['gridcell'].value_counts()

    #return just the counts
    return data


def get_gridcells_state_year(data, state, year, exclude = False):
    """Given a state and year, returns the count for each gridcells accross range for that state in that year"""
    """modify to also exclude top observers -- and huh, excluding obs over 50 has no effect on gridcell counts. Gotta get down to 20 to see any real diff"""
    """even excluding 40+ only impacts wisconsin, and only 7 fewer gridcell occurrences over 6 years, the largest dif is -4 occurrences in 2023"""
    
    if exclude == True:
        #then get those top observers and exclude them...
        top_observers = get_top_observers(data, state, year)
        
        #and remove from data....
        print ("IN THE TRUE top obs = ", top_observers, len(data))
        data = data[~data['user_login'].isin(top_observers)]
        print (len(data))
    
    state_bees = data[data.place_state_name ==state] #filter by state    
    state_bees = state_bees[state_bees['observed_on'].dt.year == year]
    gridcells = state_bees['gridcell'].value_counts()

    #return just the counts
    return gridcells

#round the lats
allbees['latitude']  = allbees['latitude'].apply(round_down_to_even_first_decimal)

#round the longs
allbees['longitude']  = allbees['longitude'].apply(round_down_to_even_first_decimal)


#add the gricell column
allbees['gridcell'] = allbees['latitude'].astype(str) + "," + allbees['longitude'].astype(str)
print(allbees.head())


#now plot all gridcells by year, right nwo includes the entire range
#but first lets get rid of all years less than 2020
allbees = allbees[allbees['observed_on'].dt.year > 2019]

all_grids = allbees['gridcell'].value_counts()
print ("Number of grids all time (since 2020):", len(all_grids))
print (all_grids.head())

bees_2020 = allbees[allbees['observed_on'].dt.year == 2020]
bees_2020 = bees_2020['gridcell'].value_counts()

print (bees_2020.head())



all_grids_2020 = get_gridcells_year(allbees, 2020)
print ("Number of grids 2020:", len(all_grids_2020))

all_grids_2021 = get_gridcells_year(allbees, 2021)
print ("Number of grids 2021:", len(all_grids_2021))

all_grids_2022 = get_gridcells_year(allbees, 2022)
print ("Number of grids 2022:", len(all_grids_2022))

all_grids_2023 = get_gridcells_year(allbees, 2023)
print ("Number of grids 2023:", len(all_grids_2023))

all_grids_2024 = get_gridcells_year(allbees, 2024)
print ("Number of grids 2024:", len(all_grids_2024))

all_grids_2025 = get_gridcells_year(allbees, 2025)
print ("Number of grids 2024:", len(all_grids_2025))

#hm, so you can graph both bar chards of total gridcells, as well as boxplots of obs for each gridcell
fig = plt.figure(figsize =(9, 6))
plt.title('obs per gridcell per year')
plt.boxplot([all_grids_2020, all_grids_2021, all_grids_2022, all_grids_2023, all_grids_2024, all_grids_2025])
plt.show()


fig = plt.figure(figsize =(9, 6))


plt.title('total occupied gridcells per year')
bars = plt.bar([2020, 2021, 2022, 2023, 2024, 2025], [len(all_grids_2020), len(all_grids_2021), len(all_grids_2022), len(all_grids_2023), len(all_grids_2024), len(all_grids_2025)])
plt.bar_label(bars)
plt.show()


#UGH NOW DO BREAKDOWN BY STATE

fig1, ax1 = plt.subplots(nrows=2, ncols=2, figsize=(9, 6))
fig1.tight_layout(pad=2) 
plt.subplots_adjust(hspace=0.3)


#first Minnesota
MN_grids_2020 = len(get_gridcells_state_year(allbees, "Minnesota", 2020))
MN_grids_2021 = len(get_gridcells_state_year(allbees, "Minnesota", 2021))
MN_grids_2022 = len(get_gridcells_state_year(allbees, "Minnesota", 2022))
MN_grids_2023 = len(get_gridcells_state_year(allbees, "Minnesota", 2023))
MN_grids_2024 = len(get_gridcells_state_year(allbees, "Minnesota", 2024))
MN_grids_2025 = len(get_gridcells_state_year(allbees, "Minnesota", 2025))


ax1[0,0].set_title('Minnesota', y=0.95)
ax1[0,0].bar([2020, 2021, 2022, 2023, 2024, 2025], [MN_grids_2020, MN_grids_2021, MN_grids_2022, MN_grids_2023, MN_grids_2024, MN_grids_2025])
ax1[0,0].bar_label(ax1[0,0].containers[0])


#second Wisconsin
WI_grids_2020 = len(get_gridcells_state_year(allbees, "Wisconsin", 2020))
WI_grids_2021 = len(get_gridcells_state_year(allbees, "Wisconsin", 2021))
WI_grids_2022 = len(get_gridcells_state_year(allbees, "Wisconsin", 2022))
WI_grids_2023 = len(get_gridcells_state_year(allbees, "Wisconsin", 2023))
WI_grids_2024 = len(get_gridcells_state_year(allbees, "Wisconsin", 2024))
WI_grids_2025 = len(get_gridcells_state_year(allbees, "Wisconsin", 2025))


ax1[0,1].set_title('Wisconsin', y=0.95)
ax1[0,1].bar([2020, 2021, 2022, 2023, 2024, 2025], [WI_grids_2020, WI_grids_2021, WI_grids_2022, WI_grids_2023, WI_grids_2024, WI_grids_2025])
ax1[0,1].bar_label(ax1[0,1].containers[0])


#third Iowa
IA_grids_2020 = len(get_gridcells_state_year(allbees, "Iowa", 2020))
IA_grids_2021 = len(get_gridcells_state_year(allbees, "Iowa", 2021))
IA_grids_2022 = len(get_gridcells_state_year(allbees, "Iowa", 2022))
IA_grids_2023 = len(get_gridcells_state_year(allbees, "Iowa", 2023))
IA_grids_2024 = len(get_gridcells_state_year(allbees, "Iowa", 2024))
IA_grids_2025 = len(get_gridcells_state_year(allbees, "Iowa", 2025))


ax1[1,0].set_title('Iowa', y=0.95)
ax1[1,0].bar([2020, 2021, 2022, 2023, 2024, 2025], [IA_grids_2020, IA_grids_2021, IA_grids_2022, IA_grids_2023, IA_grids_2024, IA_grids_2025])
ax1[1,0].bar_label(ax1[1,0].containers[0])


#fourth Illinois
IL_grids_2020 = len(get_gridcells_state_year(allbees, "Illinois", 2020))
IL_grids_2021 = len(get_gridcells_state_year(allbees, "Illinois", 2021))
IL_grids_2022 = len(get_gridcells_state_year(allbees, "Illinois", 2022))
IL_grids_2023 = len(get_gridcells_state_year(allbees, "Illinois", 2023))
IL_grids_2024 = len(get_gridcells_state_year(allbees, "Illinois", 2024))
IL_grids_2025 = len(get_gridcells_state_year(allbees, "Illinois", 2025))


ax1[1,1].set_title('Illinois', y=0.95)
ax1[1,1].bar([2020, 2021, 2022, 2023, 2024, 2025], [IL_grids_2020, IL_grids_2021, IL_grids_2022, IL_grids_2023, IL_grids_2024, IL_grids_2025])
ax1[1,1].bar_label(ax1[1,1].containers[0])


plt.savefig("gridcell_occurrences_per_state.png", dpi=600)

plt.show()



#TODO -- answer the question -- does removing super observers affect the gridcell counts at all? Surprisingly it does not, not even a little bit. 
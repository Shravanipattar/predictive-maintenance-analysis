import csv

with open(r"C:\Users\SHRAVANI\Documents\archive\ai4i2020.csv", "r") as f:
    reader = csv.DictReader(f)
    data = list(reader)

print(data[0])
print(len(data))

failure_count = 0
no_failure_count = 0
for row in data:
    if row['Machine failure'] == '1':
        failure_count += 1
    else:
        no_failure_count += 1
print("Failure:", failure_count)
print("No failures:", no_failure_count)
print("Failure percentage:", (failure_count / len(data)) * 100)

avg_failure= failure_count/len(data)
avg_no_failure= no_failure_count/len(data)

print("Average failure:", avg_failure)
print("Average no failure:", avg_no_failure)

failure_wear_sum=0
no_failure_wear_sum=0
failure_count=0
no_failure_count=0

for row in data:
    wear = float(row['Tool wear [min]'])
    if row['Machine failure']== '1':
        failure_wear_sum +=wear
        failure_count +=1
    else:
        no_failure_wear_sum+=wear
        no_failure_count+=1
avg_wear_failure = failure_wear_sum/failure_count
avg_wear_no_failure = no_failure_wear_sum/no_failure_count
print("Avg tool wear (failure)", avg_wear_failure)
print("Avg tool wear (no failure)", avg_wear_no_failure)

min=0
max=0

for row in data:
    torque= float(row['Torque [Nm]'])

    if row['Machine failure']== '1':
        if max is 0 or torque>max:
            max=torque
        if min is 0 or torque<min:
            min = torque
print('Max torque(failure):', max)
print('Min torque(failure):', min)
 

max_in_all=0
min_in_all=0
for row in data:
    torque=float(row['Torque [Nm]'])
    if max_in_all is 0 or torque>max_in_all:
        max_in_all=torque
    if min_in_all is 0 or torque<min_in_all:
        min_in_all=torque
print('Max in all:', max_in_all) 
print('Min in all:', min_in_all)

l=0
m=0
h=0

for row in data:
    type=str(row['Type'])
    if row['Machine failure']=='1':
        if type=="L":
            l+=1
        elif  type=="M":

            m+=1
        else:
            
            h+=1
   

   
print('Number of failures of type L:', l)
print('Number of failures of type H:', h)
print('Number of failures of type M:', m)

l_total=0
m_total=0
h_total=0

for row in data:
    if row['Type']=='L':
        l_total+=1
    elif row ['Type']=='M':
        m_total+=1
    elif row['Type']=='H':
        h_total+=1
print("Total L:", l_total, "| Failure rate:", 235/l_total*100)
print("Total M:", m_total, "| Failure rate:", 83/m_total*100)
print("Total H:", h_total, "| Failure rate:", 21/h_total*100)



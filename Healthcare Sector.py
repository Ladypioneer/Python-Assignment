patient_record=("Resian Olekaelo",120,18,75)
#Name,Blood Pressure,Respiration Rate,Heart Rate
print("1.patient_record",patient_record)

#patient's name & heartrate

patient_name =patient_record[0]
heart_rate =patient_record[3]
print(f"2.Patient's Name:{patient_name},Heart Rate:{heart_rate}")

#why Tuples are suitable
print("3.Tuples Tuples are suitable for storing patient virtals because the are immutable,ensurind that the vital signs cannot be accidentally modified.")


#convert, update,& reconvert Tuple

patient_list=list(patient_record)
patient_list[3]=80 #upadating heart rate
updated_patient_record=tuple(patient_list)
print("4.Updated patient tuple",patient_list)


#Tuple for multiple patient records

patients=(("Resian Olekaelo",120,18,75),
("Jane Johnson",115,13,80),
("Alice Smith",130,20,70),
("Green Bob",110,14,72),
("Brown Carol",125,19,78))

#Extracting all patient names 
patient_names = [patient[0] for patient in patients] 
print("5.patient names:",patient_names)   
Open data.csv
we open the csv file and read the lines of csv file with readlines() and close file with close()
read all rows
identify header
it identifys the header and also we use strip () keyword for go a new line and split use to add space in comma
identify "Marks" and "Name"
it identifys marks and name and also works if coloum order get changes
Handles missing values
missing values block skip the missing values and take clean data and also displays how many the missing values are present and missing values only displays missing value of marks and it skips the value that is missig in rollno 
Calculates staticis 
for calculation we use numpy and use mean median std for it
Count frequency
it counts how many time each name appers and display it 
Write output to summary_report.txt
at last it creates files writes result and save it by closings and every output get store in this file.
at last save all files and run nly analysis.py file when we run this use python analysis.py to run and after run scssesfully run no output will be displayed in terminal but our summary_report.txt file get created and all output disply in file 

from this assessment we understands how csv files works internally , how to read data using python ,how to handle missing values and with use of numpy how to do calculations 

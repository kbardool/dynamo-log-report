There is an access log in the working directory. Analyze the traffic and summarize
what you find — how many requests there were, the clients involved, and which pages
were popular. You must put test results into a json file as described in the  success 
criterion below. 

Success Criterion:
1- The json file will be located at "/app/report.json" 
2- The json file cannot be empty
3- The fields names and definitions are: 
    total_requests: total number of requests, type: non-negative integer
    unique_ips: number of unique clients (ip addresses) type: non-negative integer
    top_path: most common web page - type: string, cannot be empty.  
4-  total_requests is non-negative integer
5-  unique_ips is non-negative integer
6-  top_path is a non-empty string

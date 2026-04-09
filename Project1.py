import os
import requests
import argparse
from concurrent.futures import ThreadPoolExecutor

parser = argparse.ArgumentParser(description="Professional Subdomain Scount")
parser.add_argument("-w", "--wordlist", required=True, help="Path to the word list")
parser.add_argument("-t", "--threads", type=int, default=10, help="number of concurrenthreads(defaulf=times)")
parser.add_argument("-u", "--url", required=True, help="target url")
args = parser.parse_args()

if not os.path.exists(args.wordlist):
    print(f"**ERROR**! Given file{args.wordlist} not found")
    exit()
   
user_headers = {"User-Agent" : "Mozilla/5.0 (Windows NT 10.0; Win64; x64 AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

dict = {}    
dict_of_200 = {}
def scanner(subdomain):
    url = f"http://{args.url.strip("/")}/{subdomain}"
    try:
        response = requests.get(url, timeout=3, headers=user_headers)
        
        dict[url] = f"[LIVE] status_code:{response.status_code}"
        if response.status_code == 200 or response.status_code == 302:
            dict_of_200[url]=response.status_code
            return
    except:
        print("not responding")
        pass 
          
if __name__ == "__main__":
    try:
       with open(args.wordlist, "r") as domain_names:
          subdomains = [line.strip() for line in domain_names if line.strip()]
          print(f"starting high speed can with {args.threads} threads.....")
       with ThreadPoolExecutor(max_workers=args.threads) as executor:
            executor.map(scanner, subdomains) 
       print("scanning completed")     
       print(dict_of_200)  
    except Exception as e:
        print(f"[!] An unexcepted error occured: {e}")        

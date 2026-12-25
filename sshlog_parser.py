from bench import measure #my personal benhmarking file , you re open for recomendations there
file=input("Enter the file name:")

def scan(file):
    failed_ips={}
    targated_users=set()
    sucess_ips=set()
    sucess_count=0
    with open(file) as f:
        for line in f:
            if "Failed password" in line:
                before=line.split("for")
                name=before[1].split("from")[0].replace("invalid user", "").strip()
                targated_users.add(name)
                str1=line.split("from")
                ip=str1[1].split("port")[0].strip()
                if ip not in failed_ips:
                    failed_ips[ip]=1
                else:
                    failed_ips[ip]+=1
            elif "Accepted" in line:
                sucess_count+=1
                str1 = line.split("from")
                ip = str1[1].split("port")[0].strip()
                sucess_ips.add(ip)
        top_ip=""
        highest_count=0
        for ip, count in failed_ips.items():
            if count > highest_count:
                highest_count = count 
                top_ip = ip
    total_failed = sum(failed_ips.values())
    both_ips = set(failed_ips.keys()) & sucess_ips
    return top_ip , failed_ips , targated_users , sucess_ips , total_failed , sucess_count ,both_ips , highest_count

top_ip, failed_ips , targated_users , sucess_ips , total_failed , sucess_count , both_ips , highest_count = measure(scan , file)

print(f"1. total failed attempts :{total_failed}")
print(f"2. most active failed IP :{top_ip} ({highest_count} attempts)")
print(f"3. targated username :{targated_users}")
print(f"4. sucessfull login  :{sucess_count}")
print(f"5 sucessfull login IP : {sucess_ips}")
print(f"6  IP with both events : {both_ips}")
print(f"5 sucessfull login IP : {sucess_ips}")


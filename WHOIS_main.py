import whois
from datetime import datetime


def get_first_date(date_value):
    if isinstance(date_value, list):
        return date_value[0]
    return date_value


def print_domain_info(domain):
    try:
        data = whois.whois(domain)

        print("\nDomain Name:")
        print(data.domain_name)

        print("\nRegistrar:")
        print(data.registrar)

        print("\nCreation Date:")
        print(data.creation_date)

        print("\nExpiration Date:")
        print(data.expiration_date)

        print("\nName Servers:")
        if data.name_servers:
            for ns in data.name_servers:
                print(ns)

        print_domain_age(data)

    except Exception as e:
        print(f"Error: {e}")


def print_domain_age(data):
    creation_date = get_first_date(data.creation_date)

    if not creation_date:
        print("\nDomain Age: unknown (no creation date found)")
        return

    age_days = (datetime.now() - creation_date).days
    years = age_days // 365
    days = age_days % 365

    print(f"\nDomain Age: {years} years, {days} days")


def bulk_domain_analysis(domains):
    print(f"\nAnalyzing {len(domains)} domains...\n")

    for domain in domains:
        domain = domain.strip()
        if not domain:
            continue

        print("=" * 40)
        print(f"Domain: {domain}")

        try:
            data = whois.whois(domain)
            creation_date = get_first_date(data.creation_date)

            print(f"Registrar: {data.registrar}")
            print(f"Creation Date: {creation_date}")

            if creation_date:
                age_days = (datetime.now() - creation_date).days
                print(f"Age: {age_days // 365} years, {age_days % 365} days")
            else:
                print("Age: unknown")

        except Exception as e:
            print(f"Error: {e}")

    print("=" * 40)


def main():
    while True:
        print("\nWHOIS Tool")
        print("1. Lookup a single domain")
        print("2. Bulk domain analysis")
        print("3. Exit")

        choice = input("\nChoose an option: ").strip()

        if choice == "1":
            domain = input("Enter Domain: ").strip()
            print_domain_info(domain)

        elif choice == "2":
            raw = input("Enter domains separated by commas: ")
            domains = raw.split(",")
            bulk_domain_analysis(domains)

        elif choice == "3":
            break

        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()

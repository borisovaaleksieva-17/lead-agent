import requests


def analyze_ads_txt(domain: str, lead_data_store: dict) -> dict:
    """
    Finds and analyzes a domain's ads.txt file to identify the managerdomain variable,
    reseller count, and a sample of reseller names.
    """
    clean_domain = domain.strip().lower().replace('www.', '')
    lead_data_store.setdefault(clean_domain, {'domain': clean_domain})
    ads_txt_url = f"https://{clean_domain}/ads.txt"

    results = {
        "domain": clean_domain,
        "ads_txt_found": False,
        "manager_domain_variable": "Not specified",
        "reseller_count": 0,
        "reseller_domains_sample": [],
        "error": None
    }

    try:
        response = requests.get(ads_txt_url, headers={'User-Agent': 'Mozilla/5.0'}, timeout=15)

        # This check for 404 is good, but we also need to catch other errors.
        if response.status_code == 404:
            results["error"] = "ads.txt file not found (404 Error)."
            lead_data_store[clean_domain]['ads_txt_analysis'] = results
            return results

        response.raise_for_status()  # This will trigger an HTTPError for other bad statuses (5xx, 4xx)
        results["ads_txt_found"] = True

        reseller_domains = set()
        manager_domain_list = []

        for line in response.text.splitlines():
            if '#' in line:
                line = line.split('#')[0]
            line = line.strip()
            if not line:
                continue

            if 'managerdomain=' in line.lower():
                try:
                    value = line.split('=')[1].strip()
                    manager_domain_list.append(value)
                    continue
                except IndexError:
                    pass

            fields = [field.strip() for field in line.split(',')]
            if len(fields) < 3:
                continue

            relationship = fields[2].upper()
            if relationship == 'RESELLER':
                reseller_domains.add(fields[0])

        if len(manager_domain_list) == 1:
            results["manager_domain_variable"] = manager_domain_list[0]
        elif len(manager_domain_list) > 1:
            results["manager_domain_variable"] = f"Warning: Multiple entries found - {', '.join(manager_domain_list)}"

        results["reseller_count"] = len(reseller_domains)
        results["reseller_domains_sample"] = sorted(list(reseller_domains))

    # ---- START OF THE FIX ----
    except requests.exceptions.RequestException as e:
        # This will catch connection errors, timeouts, invalid URLs, etc.
        results["error"] = f"A network error occurred: {e}"
    # ---- END OF THE FIX ----

    lead_data_store[clean_domain]['ads_txt_analysis'] = results
    return results
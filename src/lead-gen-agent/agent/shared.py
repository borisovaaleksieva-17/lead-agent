import re

def is_valid_domain_syntax(domain_string: str) -> bool:
    # # Remove any leading/trailing protocol or www. for the regex check
    # cleaned_domain = re.sub(r'^(http|https)://', '', domain_string, flags=re.IGNORECASE)
    # cleaned_domain = cleaned_domain.lstrip('www.').rstrip('/')

    # Regex based on common domain name rules:
    # - Each label (part between dots) 1-63 chars.
    # - Labels can contain a-z, A-Z, 0-9, and hyphens.
    # - Labels cannot start or end with a hyphen.
    # - TLD (last part) must be at least 2 characters.
    # - Total length typically max 253-255 chars (excluding trailing dot).
    domain_regex = re.compile(
        r'^(?:[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?\.)+'  # Subdomains and main domain labels
        r'[a-zA-Z]{2,63}$'  # Top-Level Domain (TLD) - 2 to 63 letters
    )
    
    # Also check overall length (max 253 characters is a common limit)
    if len(domain_string) > 253:
        return False

    return bool(domain_regex.match(domain_string))
# import csv
import requests
# from pathlib import Path


def my_sellers_json_tool(url: str, lead_data_store: dict) -> str:
    """Fetches and returns the content of a sellers.json file from a URL."""
    # Try to extract the domain from the URL to update the data store.
    try:
        domain = url.split('//')[-1].split('/')[0].replace('www.', '')
        lead_data_store.setdefault(domain, {'domain': domain})
        lead_data_store[domain]['sellers_json_checked'] = 'Yes'
    except:
        # Silently pass if the URL format is unexpected.
        pass

    # Validate that the input is a proper URL.
    if not url or not url.startswith(('http://', 'https://')):
        return "Error: Invalid URL. Please provide a full URL for sellers.json."

    # Make the web request to fetch the file content.
    try:
        headers = {'User-Agent': 'Mozilla/5.0'}
        response = requests.get(url, headers=headers, timeout=15)
        response.raise_for_status()
        return response.text
    except Exception as e:
        return f"Error fetching sellers.json from {url}: {e}."


# def save_leads_to_csv(filename: str, lead_data_store: dict) -> str:
#     """Saves the contents of the in-memory lead_data_store to a CSV file."""
#     # Check if any data has been collected before trying to save.
#     if not lead_data_store:
#         return "Error: No data has been collected to save."

#     # Ensure the filename has a .csv extension.
#     if not filename.lower().endswith('.csv'):
#         filename += '.csv'

#     # Define the save path to be in the same directory where the agent is run.
#     file_path = Path(filename)

#     # Define all possible headers for the CSV file.
#     headers = [
#         'domain', 'category', 'total_visits', 'us_visits', 'us_traffic_percentage',
#         'risks_found', 'prebid_info', 'sellers_json_checked', 'authors_detected',
#         'uses_auto_writer', 'ai_image_rate'  # Flattened key for AI images
#     ]

#     try:
#         # Open the file for writing.
#         with open(file_path, 'w', newline='', encoding='utf-8') as csvfile:
#             # Use DictWriter to handle writing dictionaries to rows easily.
#             # extrasaction='ignore' prevents errors if a key is in the data but not in the headers.
#             writer = csv.DictWriter(csvfile, fieldnames=headers, extrasaction='ignore')
#             writer.writeheader()

#             # Process each domain's data before writing.
#             for data in lead_data_store.values():
#                 # The 'ai_images' key holds a dictionary. We extract the 'ai_rate' for a clean CSV.
#                 if 'ai_images' in data and isinstance(data['ai_images'], dict):
#                     data['ai_image_rate'] = data['ai_images'].get('ai_rate', 'N/A')
#                 writer.writerow(data)

#         saved_count = len(lead_data_store)
#         # Clear the in-memory store after saving to start fresh.
#         lead_data_store.clear()

#         return f"Success! {saved_count} lead(s) saved to '{file_path}'."
#     except IOError as e:
#         return f"Error writing to file '{file_path}': {e}"
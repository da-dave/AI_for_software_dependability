import urllib.request
import urllib.parse
import json

def get_coordinates(location: str) -> tuple[float, float]:
    """
    Retrieves the latitude and longitude for a given location using a web service.

    Args:
        location: The name of the location (e.g., "Eiffel Tower, Paris").

    Returns:
        A tuple containing (latitude, longitude) as floats.

    Raises:
        requests.exceptions.RequestException: If the network request fails.
        ValueError: If the coordinates cannot be parsed from the response.
    """
    # Using OpenCage Geocoding API as an example.
    # NOTE: A real implementation would require an API key.
    # For this example to run without a key, we'll use a placeholder structure
    # that assumes a successful response format.
    # In a real scenario, replace 'YOUR_API_KEY' and the URL.
    API_KEY = "YOUR_API_KEY"
    base_url = "https://api.opencagedata.com/geocode/v1/json"
    
    params = {
        'q': location,
        'key': API_KEY
    }
    
    query = urllib.parse.urlencode(params)
    url = f"{base_url}?{query}"

    try:
        with urllib.request.urlopen(url) as response:
            if response.getcode() != 200:
                raise Exception(f"API returned status code {response.getcode()}")
            
            data = response.read().decode('utf-8')
            result = json.loads(data)
            
            if result.get('results'):
                # Assuming the first result is the correct one
                first_result = result['results'][0]
                geometry = first_result['geometry']
                
                latitude = geometry['lat']
                longitude = geometry['lng']
                
                return float(latitude), float(longitude)
            else:
                raise ValueError(f"No results found for location: {location}")

    except urllib.error.URLError as e:
        raise ConnectionError(f"Failed to reach the geocoding service: {e.reason}")
    except Exception as e:
        # Catching JSON parsing errors or other unexpected issues
        raise RuntimeError(f"An error occurred during API interaction or parsing: {e}")

if __name__ == '__main__':
    # This block is for testing and will likely fail without a real API key
    try:
        lat, lon = get_coordinates("Eiffel Tower, Paris")
        print(f"Coordinates for Eiffel Tower: ({lat}, {lon})")
    except (ConnectionError, RuntimeError, ValueError) as e:
        print(f"Error: {e}")

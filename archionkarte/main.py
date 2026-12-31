import argparse
import logging

from archionkarte.output import (
    save_geojson,
    write_df_to_geojson,
    write_df_to_geojson_gov,
)
from archionkarte.preprocessing import (
    get_df,
    get_df_gov,
    get_gov_id,
    get_long_and_lat,
    scrape_archion_content,
)


def _parse_args() -> argparse.Namespace:
    """Parse the command line arguments.

    Returns:
    argparse.Namespace
        Object that holds the parsed arguments as attributes.

    """
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--url",
        help="URL to Archion web page",
        required=True,
    )
    parser.add_argument(
        "--archive",
        help="Name of archive",
        required=True,
    )
    parser.add_argument(
        "--district",
        help="Name of district",
        required=True,
    )
    parser.add_argument(
        "--path",
        help="Output path",
        required=True,
    )
    parser.add_argument(
        "--gov",
        help="Enable GOV processing",
        action="store_true",
    )
    return parser.parse_args()


def main() -> None:
    """Create and save GeoJSON based on user settings."""
    # Logging Config
    logging.basicConfig(level=logging.INFO)

    # Parser Config
    args = _parse_args()

    # Define URL
    url = args.url

    # Web Scraping
    archive_list, link_list = scrape_archion_content(url)

    # Define Archive Name
    archive_name = args.archive

    # Define District Name
    district_name = args.district

    # Get Latitude and Longitude
    lat, long = get_long_and_lat(archive_list)

    # Get GOV ID
    if args.gov:
        gov = get_gov_id(archive_list)

    # Get DataFrame
    if args.gov:
        df = get_df_gov(
            archive_list,
            link_list,
            archive_name,
            district_name,
            gov,
            lat,
            long,
        )
    else:
        df = get_df(
            archive_list,
            link_list,
            archive_name,
            district_name,
            lat,
            long,
        )

    # Create GeoJSON
    if args.gov:
        geojson_archion = write_df_to_geojson_gov(df)
    geojson_archion = write_df_to_geojson(df)

    # Save to GeoJSON
    save_geojson(args.path, geojson_archion)


if __name__ == "__main__":
    main()

Location Tagger – Pincode & Building Identification using OpenStreetMap

Overview
This project implements an offline, self-hosted location tagging service that maps latitude–longitude coordinates to structured location information using OpenStreetMap (OSM) data.
Given GPS coordinates, the system identifies:
•	The corresponding postal code (pincode)
•	The building the coordinate belongs to (if applicable), using OSM building way IDs
The service is exposed via a FastAPI-based REST API and is designed for logistics and delivery optimization use cases, where accuracy, scalability, and control over data are essential.
________________________________________
Problem Statement
In logistics and delivery systems, raw latitude–longitude coordinates are insufficient for operational decision-making. Practical systems require:
1.	Mapping coordinates to postal regions
2.	Identifying whether multiple delivery points lie within the same physical building
3.	Supporting batch lookups efficiently
4.	Avoiding dependency on third-party reverse-geocoding APIs that introduce latency, cost, and rate limits
This project addresses these requirements using offline OpenStreetMap data.
________________________________________
Why OpenStreetMap (OSM)?
OpenStreetMap provides an open, flexible, and extensible geographic data model that enables:
•	Offline and self-hosted operation
•	No API rate limits or usage costs
•	Fine-grained control over spatial logic
•	Custom extensions for domain-specific workflows
This makes OSM particularly suitable for large-scale logistics and delivery applications.
________________________________________
High-Level Approach
The system performs spatial enrichment of GPS coordinates using preprocessed OSM data and exposes the logic through a REST API.
At a high level:
1.	Input GPS coordinates are converted into geometric points
2.	Spatial queries are performed against OSM-derived datasets
3.	Results are returned in a structured, API-friendly format
________________________________________
Pincode Identification Logic
The pincode lookup follows a hierarchical and robust strategy:
1.	Convert the latitude–longitude into a geometric point
2.	Check whether the point lies inside any postal-code polygon
3.	If a polygon match is found:
•	Return the associated addr:postcode
•	Mark the result confidence as polygon
4.	If no polygon contains the point:
•	Find the nearest address point that has a pincode
•	Mark the confidence as nearest_point
5.	If neither approach yields a result:
•	Return not_found
This approach prioritizes accuracy, while ensuring graceful fallback in cases of incomplete data.
________________________________________
Handling Multiple Deliveries Within the Same Building
In real-world delivery scenarios, it is common for multiple delivery points to exist within the same physical building (for example, different apartments or offices inside one structure). Treating each GPS coordinate independently can lead to inefficient routing, where a delivery person unnecessarily leaves and re-enters the same building multiple times.
To handle this correctly, the system leverages OSM building way IDs.
Building-Level Grouping Strategy
•	In OpenStreetMap, each building is represented as a way with a unique OSM way ID
•	When a coordinate intersects a building polygon, its way ID is returned
•	If multiple latitude–longitude points resolve to the same OSM way ID, they are considered part of the same physical building
•	Such points are grouped together as a single delivery unit
Why This Matters
•	OSM way IDs uniquely represent physical structures
•	Grouping by building ID is more reliable than distance-based clustering alone
•	All deliveries within a building can be completed in one visit
•	This avoids unnecessary back-and-forth movement
•	Overall delivery time and operational overhead are reduced
This logic ensures delivery sequencing is based on actual building structure, not just proximity, resulting in more realistic and efficient delivery workflows.
________________________________________
Dataset Handling
•	Raw OSM .pbf files and derived GeoJSON datasets are not included in this repository
•	Data extraction and preprocessing are performed offline
•	This repository intentionally focuses on application logic, not raw data storage
This follows industry-standard practices for handling large geospatial datasets and sensitive location data.


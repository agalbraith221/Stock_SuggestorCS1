#! /bin/bash

SERVICE_NAME="stocksuggestor-api"
REGION="northamerica-northeast2"

# Delete the container
gcloud run services delete $SERVICE_NAME --platform managed --region $REGION

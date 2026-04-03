-- Configuration de l'accès au Bucket S3
CREATE OR REPLACE STAGE HOUSE_PRICING_DB.ML_WORKSPACE.S3_HOUSE_STAGE
    URL = 's3://logbrain-datalake/datasets/house_price/'
    -- Si le bucket est public, pas besoin de credentials. 
    -- Sinon, on utilise une STORAGE INTEGRATION.
    DIRECTORY = (ENABLE = TRUE);

-- Définition du format de fichier JSON
CREATE OR REPLACE FILE FORMAT HOUSE_PRICING_DB.ML_WORKSPACE.JSON_FORMAT
    TYPE = 'JSON'
    STRIP_OUTER_ARRAY = TRUE; 
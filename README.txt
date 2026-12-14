PLANTCARE AI - READY-TO-DEPLOY PYTHON WEBSITE

FILES
- app.py: Flask website
- requirements.txt: Python packages
- Procfile: web server start command
- render.yaml: Render deployment settings

IMPORTANT ABOUT THE AI
The website includes an embedded public plant-leaf image classifier from Hugging Face Space:
https://huggingface.co/spaces/amritrajbhagat31/plant-disease-detector
The model card says it classifies 38 categories across 14 crops, trained using PlantVillage and PlantDoc data. It is an educational model, not a reliable agricultural diagnosis. The detector is a separate service; if that service is unavailable, the website's own care-information pages still load.

DEPLOYMENT (NO VS CODE NEEDED)
1. Extract this ZIP on your computer.
2. Open GitHub in your browser and create a NEW repository named PlantCareAI.
3. Choose Add file > Upload files.
4. Upload the FOUR files from this folder (app.py, requirements.txt, Procfile, render.yaml). Upload the files themselves, not the ZIP.
5. Commit the changes.
6. Open Render in your browser and sign in.
7. Choose New > Web Service, connect GitHub, and select PlantCareAI.
8. Choose the Free plan. Build command: pip install -r requirements.txt
   Start command: gunicorn app:app
9. Click Deploy. Render will provide a public onrender.com URL when deployment succeeds.

FREE HOSTING NOTE
Render free web services can sleep after 15 minutes without traffic and may take around a minute to wake up. Their local filesystem is temporary. See https://render.com/docs/free

AI MODEL REFERENCE
https://huggingface.co/amritrajbhagat31/plant-disease-vit
The model card reports 38 classes across 14 crops and gives an external PlantDoc test top-1 score of 69.1%; actual results vary. It is not a substitute for expert advice.

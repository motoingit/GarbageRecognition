
//
npx -y create-next-app@latest --help

//
mkdir -Force backend, iot, iot/esp32_cam, iot/esp32_bot_patroller, model_training;
npx -y create-next-app@latest frontend --ts --no-tailwind --eslint --app --no-src-dir --import-alias "@/*" --use-npm --yes

//
cd frontend
npm install leaflet leaflet-routing-machine



//--------
FRONTEND - CMD


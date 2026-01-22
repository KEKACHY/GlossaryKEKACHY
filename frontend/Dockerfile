FROM node:20

WORKDIR /frontend

COPY package.json package-lock.json ./

RUN npm ci

COPY . /frontend

ENV HOST=0.0.0.0 

ENV PORT=8000

CMD ["npm", "run", "dev"]

# IoT Docker Project (Socket)

## 📌 Description
This project is a simple IoT system using Docker.  
It consists of two containers:
- Sensor (sender)
- Server (receiver)

The sensor sends temperature data to the server using socket communication.

---

## 🧠 Architecture

Sensor ---> Server

---

## 📁 Project Structure

- server.py: receives data
- sensor.py: sends data
- Dockerfile: builds the image
- docker-compose.yml: runs the containers

---

## ▶️ How to Run

```bash
docker compose up --build
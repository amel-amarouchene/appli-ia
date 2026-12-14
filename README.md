# Mon assistant IA local – Docker Compose

Projet réalisé par Amel Amarouchene dans le cadre du TP « Déployer un assistant IA local avec Docker Compose ».

## Ce que fait le projet

Un assistant IA (chat) qui tourne entièrement en local, sans clé API, avec deux conteneurs :
- **ollama** : serveur qui exécute le modèle de langage `llama3.2:1b` (stocké dans le volume `ollama-data`) ;
- **web** : interface de chat Streamlit qui interroge Ollama via `http://ollama:11434`.

Améliorations : prompt système configurable (`SYSTEM_PROMPT`), healthcheck sur ollama, interface personnalisée.

## Lancer le projet

1. Construire et démarrer la stack : `docker compose up -d --build`
2. Télécharger le modèle (une seule fois) : `docker compose exec ollama ollama pull llama3.2:1b`
3. Ouvrir l'interface : http://localhost:8501

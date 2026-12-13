# Projects

//the stars means how I can talk and explain the projects technicaly also how i feel the prject is relevent [1-5]

## Maintenance Prédictive 4.0 par Machine Learning & IoT [4 stars]

- Role: Ingénieur Électrique & Maintenance / ML Engineer
- Timeline: 2025-2026
- Domain: [Maintenance Prédictive, Machine Learning, AutoML, Industrie 4.0, CND, IoT, Traitement de Signal]
- Tools used: [Python, TPOT, Auto-WEKA, Streamlit, Pandas, Scikit-learn, Seaborn, Java]
- Description: Conception et déploiement d'une solution de détection précoce des défaillances critiques basée sur des architectures AutoML (TPOT par algorithmes génétiques vs Auto-WEKA par optimisation bayésienne) appliquées à des séries temporelles multi-capteurs IoT industriels (vibrations, température, courant, acoustique). Traitement avancé du signal et extraction de composantes fréquentielles IMF via décomposition modale empirique (EMD) pour éliminer les fuites de données structurelles (*data leakage*). Modélisation complétée par un diagnostic CND par analyse physico-chimique d'huile (viscosité ISO 3104, TAN, teneur en eau) et monitoring temps réel des indicateurs de santé machine (Health Score, RUL).
- Key achievements:
  - Détection et résolution d'un data leakage structurel sur signaux capteurs bruts par décomposition modale empirique (EMD/IMF), garantissant une robustesse prédictive en conditions réelles
  - Benchmark algorithmique rigoureux en validation croisée Leave-One-Group-Out (LOGO) sur machines industrielles non vues, confirmant la supériorité de l'optimisation bayésienne face aux algorithmes génétiques
  - Modélisation CND multi-paramétrique par analyse d'huile industrielle : viscosité cinématique (ISO 3104 à 40°C et 100°C), indice d'acidité (TAN), ferrographie particulaire et teneur en eau (<0,1% Karl Fischer)
  - Conception d'une interface de monitoring temps réel sous Streamlit surveillant les indicateurs clés de maintenance : Health Score composite (0-100%), Remaining Useful Life (RUL), probabilité de panne et journal d'alarmes horodaté
  - Contribution directe aux objectifs d'excellence opérationnelle : anticipation des pannes critiques, diminution drastique des arrêts non planifiés et allongement de la durée de vie des équipements

## Simulation d'un Bras Robotique Joueur d'Échecs [3 stars]

- Role: Ingénieur Robotique & Simulation
- Timeline: 2025-2026
- Domain: [Robotique, Mécatronique, Cinématique Inverse, Simulation 3D]
- Tools used: [Python, PyBullet, URDF, Algorithmique]
- Description: Développement d'un environnement de simulation (PyBullet) pour un bras robotique open-source (URDF) destiné à jouer aux échecs de manière autonome contre un humain. L'objectif actuel s'est concentré sur la modélisation mathématique des mouvements avant l'intégration d'un moteur d'intelligence artificielle.
- Key achievements:
  - Intégration et interfaçage d'un modèle 3D (URDF) dans le moteur physique PyBullet (Python)
  - Implémentation algorithmique de la Cinématique Inverse (IK) pour calculer les angles articulaires et atteindre des coordonnées spatiales précises (ex: case E4)
  - Conception d'une architecture modulaire préparant l'intégration future d'un modèle ML/Vision pour l'analyse en temps réel de l'échiquier

## Precision Agriculture IoT Ecosystem [5 stars]

- Role: Concepteur / Développeur Embarqué
- Timeline: 2025-2026
- Domain: [IoT, Systèmes Embarqués, Intelligence Artificielle, Prototypage Matériel]
- Tools used: [Arduino Nano, ESP32, LoRa, TensorFlow Lite, Python]
- Description: Écosystème IoT d'irrigation intelligente orchestrant des nœuds capteurs (Arduino Nano + LoRa) et une unité centrale de décision (ESP32 + logique floue). Prototypage matériel complet incluant un dashboard de monitoring en temps réel et un modèle TFLite déployé sur smartphone pour la détection de maladies foliaires.
- Key achievements:
  - 🏆 1er Prix au Hack The Intelligence (AISEC International Summit 2026)
  - Prototypage matériel et architecture de bout-en-bout (capteurs, communication LoRa, décision embarquée)
  - Modèle TFLite déployé sur smartphone pour la détection de maladies foliaires

## Traduction ASL par Vision Artificielle Temps Reel [2 stars]

- Role: Ingénieur IA / Vision par ordinateur
- Timeline: 2025-2026
- Domain: [Vision par ordinateur, Deep Learning, Edge AI, IA Temps Réel]
- Tools used: [Python, MediaPipe, Transformer, GRU, CNN, TensorFlow Lite]
- Description: Conception d'un système d'intelligence artificielle pour la traduction de la langue des signes en temps réel. Extraction spatiale des points d'articulation (MediaPipe) et implémentation d'une architecture d'Ensemble Learning combinant Transformer, GRU et CNN pour l'analyse spatio-temporelle des gestes dynamiques. Intégration d'un module de collecte de données interactif permettant aux utilisateurs d'enrichir le dataset et de personnaliser l'apprentissage.
- Key achievements:
  - 🏆 2ème Prix à la Vision AI Competition (EMSI Marrakech 2026)
  - Architecture Deep Learning hybride par vote (Transformer 60%, GRU 30%, CNN 10%)
  - Fusion et compression du modèle d'ensemble via TFLite (0.7 MB, 94% de précision) pour un déploiement Edge optimal
  - Implémentation d'une fonctionnalité de Data Collection participative pour l'entraînement continu
  - Déploiement d'un pipeline d'inférence temps réel à très faible latence

## Détection d'anomalies Smartgrid (Clustering) [4 stars]

- Role: Ingénieur Électrotechnique / ML Engineer
- Timeline: 2025-2026
- Domain: [Réseaux Électriques, Edge AI, Smartgrid, Machine Learning, IoT]
- Tools used: [Python, KMeans, DBSCAN, GMM]
- Description: Comparaison des algorithmes KMeans, DBSCAN et GMM sur des données IoT de réseaux électriques (Smartgrids). Évaluation des performances (Precision, Recall, Silhouette score) et création d'un dashboard de visualisation des clusters pour le monitoring d'anomalies.
- Key achievements:
  - Évaluation multi-algorithmique avec métriques de clustering avancées (Silhouette score, Precision, Recall)
  - Développement d'un dashboard interactif pour la visualisation des anomalies du réseau

## Voiture Telecommandee Arduino [2 stars]

- Role: Concepteur / Developpeur embarque
- Timeline: 2023-2024
- Domain: [Systemes embarques, Electronique, Robotique]
- Tools used: [Arduino, Telecommande infrarouge, Pont en H, Servomoteur, Capteur ultrasonique]
- Description: Voiture telecommandee pilotee par telecommande infrarouge. Commande des moteurs DC via un pont en H, direction assuree par un servomoteur, avec evitement d'obstacles par capteur ultrasonique.
- Key achievements:
  - Pilotage des moteurs DC via pont en H (commande de vitesse et sens de rotation)
  - Evitement d'obstacles autonome par capteur ultrasonique

## Commande d'un Gradateur via Arduino et Simulink [3 stars]

- Role: Ingénieur Électronique de Puissance & Systèmes Embarqués
- Timeline: 2025-2026
- Domain: [Électronique de Puissance, Systèmes Embarqués, Contrôle Commande]
- Tools used: [Arduino, MATLAB Simulink, Électronique analogique]
- Description: Réalisation d'un système de commande de gradateur modélisé sous Simulink, piloté en temps réel par des données d'entrée réelles acquises via une carte Arduino et un potentiomètre.
- Key achievements:
  - Interfaçage Hardware-in-the-Loop (HIL) entre l'environnement Simulink et la carte Arduino
  - Contrôle et régulation de puissance en temps réel pour piloter l'angle d'amorçage du gradateur

## Reconnaissance Audio et Analyse Spectrale [1 star]

- Role: Ingénieur Traitement du Signal
- Timeline: 2023-2024
- Domain: [Traitement du Signal, Analyse Fréquentielle, Mathématiques Appliquées]
- Tools used: [MATLAB, FFT, Intercorrélation]
- Description: Conception d'un outil de comparaison et d'identification de signaux sonores sous MATLAB. Exploitation de l'analyse fréquentielle (FFT) et de l'intercorrélation pour isoler les correspondances entre les échantillons.
- Key achievements:
  - Implémentation d'algorithmes d'analyse spectrale (Transformée de Fourier Rapide)
  - Détection de similarités sonores automatisée par calcul d'intercorrélation temporelle

## SmartStruct : Éclairage Public Piézoélectrique (IoT) [2 stars]

- Role: Ingénieur Concepteur Électrique & IoT
- Timeline: 2025-2026
- Domain: [Smart City, IoT, Energy Harvesting, Énergies Renouvelables]
- Tools used: [Dalles Piézoélectriques, Microcontrôleurs, Capteurs IoT, Prototypage Matériel]
- Description: Conception d'un système hybride de récupération d'énergie (Energy Harvesting) visant à réduire de 40% la facture énergétique des communes. Le système convertit l'énergie cinétique urbaine (piétons, véhicules) en électricité pour l'éclairage public via des dalles piézoélectriques connectées (IoT).
- Key achievements:
  - Réalisation d'un prototype fonctionnel (PoC) validant le concept de conversion piézoélectrique urbaine
  - Présentation du prototype lors du hackathon du congrès COCIA'26 (EST Casablanca)

## FindSpot : Gestion Intelligente de Parking (Conception) [1 stars]  

- Role: Ingénieur Systèmes & Électrique
- Timeline: 2025-2026
- Domain: [Smart City, Ingénierie Systèmes, Vision par ordinateur, IoT]
- Tools used: [Architecture Systèmes, Conception matérielle, Capteurs]
- Description: Conception globale d'une solution de gestion intelligente de parking associant vision par ordinateur (détection de places libres) et infrastructure logicielle. Projet collaboratif mené pour une compétition au sein d'une équipe pluridisciplinaire (Data Analyst, Software, IA, Hardware).
- Key achievements:
  - Architecture du système reliant l'infrastructure matérielle (caméras/capteurs électriques) aux modules IA et Logiciels
  - Gestion d'un projet technique innovant en équipe interfonctionnelle (Software / Hardware / IA)

## Contrôle Qualité Intelligent de Pare-Brises Automobiles [2 stars]

- Role: Chef de Projet & ML Engineer
- Timeline: 2025-2026
- Domain: [Vision Industrielle, Gestion de Projet, Computer Vision, Industrie 4.0]
- Tools used: [YOLOv8, OpenCV, Python, Caméras Industrielles, Planification]
- Description: Étude et planification complète (Business Case, Cahier des charges, Analyse des risques, Gestion budgétaire) d'un système automatisé de vision industrielle pour l'inspection de défauts sur des pare-brises automobiles.
- Key achievements:
  - Gestion de projet complète (de l'initiation à la clôture) avec dimensionnement financier (VAN, ROI)
  - Modélisation d'une architecture d'inspection qualité matérielle (caméras GigE) et logicielle (algorithme YOLOv8)

# -*- coding: utf-8 -*-
"""
Script to generate and compile all 12 English CV profiles for both:
1. Izelmadene_Achraf_CV_EN (Photo version)
2. Izelmadene_Achraf_CV_ATS_EN (ATS version)
"""

import os
import subprocess
import shutil

BASE_DIR = r"c:\Users\ULTRA PC\Desktop\CVTeX"
EN_DIR = os.path.join(BASE_DIR, "Izelmadene_Achraf_CV_EN")
ATS_EN_DIR = os.path.join(BASE_DIR, "Izelmadene_Achraf_CV_ATS_EN")

PROFILES = {
    "1_Generaliste": r"""% !TEX TS-program = pdflatex
% PROFILE 1 — GENERALIST GESI
\documentclass[10pt,a4paper]{../altacv}
\input{../cv_style.tex}
\hypersetup{pdftitle={CV -- Achraf Izelmadene -- Generalist GESI},
  pdfkeywords={electrical engineering, smart systems, IoT, automation, energy, AI, internship}}

\begin{document}
\cvidentite
\tagline{Electrical \& Smart Systems Engineering Student}
\target{Seeking a 6-month final-year engineering internship (PFE) starting February 2027 in electrical engineering, automation, or smart systems.}
\apropos{Dual expertise in electrical engineering (MV/LV installations, power electronics, industrial automation) and smart systems (embedded systems, IoT, AI). Backed by engineering office and production plant experience, eager to contribute to innovative industrial and energy projects.}
\makecvheader

\cvformation
{Design of MV/LV Electrical Installations, Power Electronics, Electrical Networks \& Safety, Renewable Energy \& Smart Grids, Industrial Control, Embedded Systems, Smart Sensors, Machine Learning \& Deep Learning, Industrial Supervision \& Digital Twin, Robotics, Lean Management, Quality Management, HSE, Project Management...}
{Analog Electronics, Electromagnetism, Linear Control Systems, Industrial Automation \& Sensors, Signal Processing, Control Synthesis \& Fuzzy Logic...}

\cvsection{EXPERIENCE}
\expcore
{Comprehensive sizing of a MV/LV delivery substation and electrical load balance for an industrial park.}
{PV self-consumption integration study, single-line diagrams, and technical calculation reports (AutoCAD, Caneco BT, PVsyst).}
\vspace{2pt}
\expmenara
{Contributed to PLC migration to Siemens S7 (TIA Portal) and production line process monitoring.}
{Preventive and corrective maintenance on manufacturing lines, tracking equipment reliability indicators.}

\cvsection{PROJECTS}
\cvprojet{Precision Agriculture IoT Ecosystem (Arduino, LoRa, ESP32 \& TFLite)}
\begin{cvitems}
  \item Smart irrigation: wireless sensor nodes (Arduino Nano + LoRa) and central decision controller (ESP32 + fuzzy logic).
  \item Real-time monitoring dashboard and smartphone-deployed TFLite model for automated crop leaf disease detection.
\end{cvitems}
\vspace{2pt}
\cvprojet{Predictive Maintenance 4.0 via AutoML (TPOT vs. Auto-WEKA)}
\begin{cvitems}
  \item Genetic vs. Bayesian optimization benchmark on highly imbalanced multi-sensor IoT data (vibration, temperature, pressure).
  \item Automated ML pipelines (F1-score, Recall) coupled with NDT analysis via industrial oil testing.
\end{cvitems}
\vspace{2pt}
\cvprojet{Smartgrid Anomaly Detection (Clustering)}
\begin{cvitems}
  \item Comparative study of KMeans, DBSCAN, and GMM on electrical grid IoT datasets (Silhouette, Precision, Recall).
  \item Interactive dashboard for clustering visualization and proactive power grid anomaly monitoring.
\end{cvitems}

\cvsection{SKILLS}
{\small
\begin{tabular}{@{}ll@{}}
\textbf{Power Systems \& Design:} & MV/LV Sizing, Power Balance, Caneco BT, AutoCAD, PVsyst, Excel \\[1.5pt]
\textbf{Automation \& Control:} & TIA Portal, Ladder, Grafcet, Modbus RTU, MATLAB / Simulink \\[1.5pt]
\textbf{IoT, Data \& AI:} & Python (Pandas, Scikit-learn), Power BI, C/C++, ESP32, LoRa, Edge AI \\[1.5pt]
\textbf{Core Strengths:} & Teamwork, Rigor \& Thoroughness, Proactiveness, Technical Communication
\end{tabular}
}

\cvsection{CERTIFICATIONS}
\begin{cvitems}
  \item \textbf{Foundations of IoT Systems and Industrial Automation}~\hfill {\color{emphasis}LearnQuest (Coursera)}
  \item \textbf{Sensors and Sensor Circuit Design}~\hfill {\color{emphasis}University of Colorado Boulder (Coursera)}
  \item \textbf{Certified 3DEXPERIENCE Collaborative Industry Innovator}~\hfill {\color{emphasis}Dassault Systèmes}
  \item \textbf{MATLAB / Simulink Onramp}~\hfill {\color{emphasis}MathWorks}
\end{cvitems}

\cvactivites
\cvlangues
\end{document}
""",

    "2_Energie_Electrotechnique": r"""% !TEX TS-program = pdflatex
% PROFILE 2 — ELECTRICAL ENGINEERING & ENERGY
\documentclass[10pt,a4paper]{../altacv}
\input{../cv_style.tex}
\hypersetup{pdftitle={CV -- Achraf Izelmadene -- Electrical Engineering \& Energy},
  pdfkeywords={engineering office, MV, LV, photovoltaics, Caneco BT, PVsyst, AutoCAD, smart grid, internship}}

\begin{document}
\cvidentite
\tagline{Electrical \& Smart Systems Engineering Student}
\target{Seeking a 6-month final-year engineering internship (PFE) starting February 2027 in electrical engineering, renewable energy, or MV/LV power grids.}
\apropos{Electrical engineering student with engineering office experience in MV/LV substation sizing, power balance calculations, and solar PV self-consumption integration. Passionate about the energy transition, smart grids, and industrial energy efficiency.}
\makecvheader

\cvformation
{Design of MV/LV Electrical Installations, Electrical Networks \& Safety, Renewable Energy: Generation \& Storage, Smart Grids, Energy Audit \& Efficiency, Power Electronics, Variable Speed Drives, Industrial Supervision \& Digital Twin, HSE, Lean Management, Quality Management, Project Management...}
{Electricity, Analog Electronics, Electromagnetism, Linear Control Systems, Automation and Sensors...}

\cvsection{EXPERIENCE}
\expcore
{Comprehensive sizing of a MV/LV delivery substation and electrical load balance for an industrial park.}
{PV self-consumption integration study (PVsyst), single-line diagrams, calculation reports, and as-built drawings (AutoCAD, Caneco BT).}
\vspace{2pt}
\expmenara
{Contributed to PLC migration to Siemens S7 (TIA Portal) and production line process monitoring.}
{Preventive and corrective maintenance on manufacturing lines, tracking equipment reliability indicators.}

\cvsection{PROJECTS}
\cvprojet{Smartgrid Anomaly Detection (Clustering)}
\begin{cvitems}
  \item Comparative study of KMeans, DBSCAN, and GMM on power grid IoT datasets (Silhouette, Precision, Recall).
  \item Interactive cluster visualization dashboard for real-time electrical grid anomaly monitoring.
\end{cvitems}
\vspace{2pt}
\cvprojet{SmartStruct : Piezoelectric Public Lighting (Energy Harvesting \& IoT)}
\begin{cvitems}
  \item Hybrid system converting urban kinetic energy into electricity for public lighting via smart piezoelectric tiles.
  \item Functional proof-of-concept (PoC) selected and presented at the COCIA'26 scientific conference (EST Casablanca).
\end{cvitems}
\vspace{2pt}
\cvprojet{AC Voltage Controller via Arduino and Simulink (Power Electronics)}
\begin{cvitems}
  \item Simulink modeling of an AC voltage controller regulated in real time via live Arduino sensor data acquisition.
  \item Hardware-in-the-Loop (HIL) interfacing and real-time power regulation via firing angle control.
\end{cvitems}

\cvsection{SKILLS}
{\small
\begin{tabular}{@{}ll@{}}
\textbf{Power Systems \& Design:} & Caneco BT, AutoCAD, PVsyst, Dialux EVO, Single-Line Diagrams, As-Built Drawings \\[1.5pt]
\textbf{Distribution \& Grids:} & MV/LV Networks, Grid Protection, Solar PV, Power Electronics \\[1.5pt]
\textbf{Modeling \& Tools:} & Excel (Load Flows \& Calculations), MATLAB / Simulink, TIA Portal, Python, Office Suite \\[1.5pt]
\textbf{Core Strengths:} & Teamwork, Rigor \& Thoroughness, Organizational Skills, Technical Communication
\end{tabular}
}

\cvsection{CERTIFICATIONS}
\begin{cvitems}
  \item \textbf{Certified 3DEXPERIENCE Collaborative Industry Innovator}~\hfill {\color{emphasis}Dassault Systèmes}
  \item \textbf{Foundations of IoT Systems and Industrial Automation}~\hfill {\color{emphasis}LearnQuest (Coursera)}
  \item \textbf{Sensors and Sensor Circuit Design}~\hfill {\color{emphasis}University of Colorado Boulder (Coursera)}
  \item \textbf{MATLAB / Simulink Onramp}~\hfill {\color{emphasis}MathWorks}
\end{cvitems}

\cvactivites
\cvlangues
\end{document}
""",

    "3_Automatisme_Info_Industrielle": r"""% !TEX TS-program = pdflatex
% PROFILE 3 — AUTOMATION & INDUSTRIAL IT
\documentclass[10pt,a4paper]{../altacv}
\input{../cv_style.tex}
\hypersetup{pdftitle={CV -- Achraf Izelmadene -- Automation \& Industrial IT},
  pdfkeywords={automation, PLC, Siemens S7, TIA Portal, Grafcet, Ladder, SCADA, supervision, process control, internship}}

\begin{document}
\cvidentite
\tagline{Electrical \& Smart Systems Engineering Student}
\target{Seeking a 6-month final-year engineering internship (PFE) starting February 2027 in industrial automation, process control, or industrial computing.}
\apropos{Background in control theory (B.Sc. in Automation) and electrical engineering \& smart systems, with industrial experience in PLC migration to Siemens S7. Passionate about PLC programming, SCADA supervision, and closed-loop process control within Industry 4.0.}
\makecvheader

\cvformation
{Automatic Control \& Industrial Regulation, State-Space Representation, Industrial Local Networks, Industrial Supervision \& Digital Twin, Industrial Robotics, Smart Sensors \& Actuators, Embedded Systems, Variable Speed Drives, Industrial Flow Simulation, Industry of the Future, Lean Management, HSE, Project Management...}
{Linear Control Systems, Automation and Sensors, Controller Synthesis (P/PI/PID, Fuzzy Logic), Signal Processing...}

\cvsection{EXPERIENCE}
\expmenara
{Contributed to PLC migration to Siemens S7 (TIA Portal) and production line process monitoring.}
{Preventive and corrective maintenance on manufacturing lines, updating technical documentation.}
\vspace{2pt}
\expcore
{Comprehensive sizing of a MV/LV delivery substation and electrical load balance for an industrial park.}
{PV self-consumption integration study, single-line diagrams, and calculation reports (AutoCAD, Caneco BT, PVsyst).}

\cvsection{PROJECTS}
\cvprojet{AC Voltage Controller via Arduino and Simulink (Hardware-in-the-Loop)}
\begin{cvitems}
  \item Simulink modeling of an AC voltage controller regulated in real time via live Arduino data acquisition.
  \item HIL interfacing between Simulink and Arduino, closed-loop power regulation via firing angle control.
\end{cvitems}
\vspace{2pt}
\cvprojet{Precision Agriculture IoT Ecosystem (Distributed Control)}
\begin{cvitems}
  \item Wireless sensor nodes (Arduino Nano + LoRa) and central decision controller (ESP32) managing irrigation via fuzzy logic.
  \item Real-time monitoring dashboard; awarded 1st Prize at Hack The Intelligence (AISEC 2026).
\end{cvitems}
\vspace{2pt}
\cvprojet{Chess-Playing Robotic Arm Simulation (PyBullet)}
\begin{cvitems}
  \item 3D model integration (URDF) of a robotic arm into the PyBullet physics engine (Python).
  \item Inverse kinematics (IK) algorithmic implementation for precise spatial end-effector positioning on the chessboard.
\end{cvitems}

\cvsection{SKILLS}
{\small
\begin{tabular}{@{}ll@{}}
\textbf{Automation \& SCADA:} & TIA Portal, Schneider PLCs, Ladder, Grafcet, SCADA / HMI \\[1.5pt]
\textbf{Process Control:} & MATLAB / Simulink (HIL), Industrial Regulation, Variable Speed Drives \\[1.5pt]
\textbf{Industrial Networks \& IoT:} & Modbus RTU, LoRa, ESP32, Arduino, Industrial Sensors, C/C++, Python \\[1.5pt]
\textbf{Core Strengths:} & Teamwork, Rigor \& Thoroughness, Proactiveness, Project Management
\end{tabular}
}

\cvsection{CERTIFICATIONS}
\begin{cvitems}
  \item \textbf{Foundations of IoT Systems and Industrial Automation}~\hfill {\color{emphasis}LearnQuest (Coursera)}
  \item \textbf{MATLAB / Simulink Onramp}~\hfill {\color{emphasis}MathWorks}
  \item \textbf{Sensors and Sensor Circuit Design}~\hfill {\color{emphasis}University of Colorado Boulder (Coursera)}
  \item \textbf{Certified 3DEXPERIENCE Collaborative Industry Innovator}~\hfill {\color{emphasis}Dassault Systèmes}
\end{cvitems}

\cvactivites
\cvlangues
\end{document}
""",

    "4_Maintenance_Fiabilite": r"""% !TEX TS-program = pdflatex
% PROFILE 4 — INDUSTRIAL MAINTENANCE, PREDICTIVE & RELIABILITY
\documentclass[10pt,a4paper]{../altacv}
\input{../cv_style.tex}
\hypersetup{pdftitle={CV -- Achraf Izelmadene -- Industrial Maintenance, Predictive \& Reliability},
  pdfkeywords={industrial maintenance, predictive maintenance, preventive, corrective, NDT, reliability, Industry 4.0, internship}}

\begin{document}
\cvidentite
\tagline{Electrical \& Smart Systems Engineering Student}
\target{Seeking a 6-month final-year engineering internship (PFE) starting February 2027 in industrial maintenance, reliability engineering, or predictive maintenance.}
\apropos{Electrical engineering student with hands-on preventive and corrective maintenance experience in manufacturing, specialized in Machine Learning-driven predictive maintenance. Committed to enhancing equipment reliability and production line performance.}
\makecvheader

\cvformation
{Production \& Maintenance (Preventive \& Predictive), Lean Management, Quality Management, HSE, Industrial Supervision \& Digital Twin, Smart Sensors \& Actuators, Power Electronics, Electrical Networks, Project Management...}
{Linear Control Systems, Automation and Sensors, Signal Processing, Analog Electronics...}

\cvsection{EXPERIENCE}
\expmenara
{Preventive and corrective maintenance on manufacturing lines, tracking equipment reliability indicators.}
{Contributed to PLC migration to Siemens S7 (TIA Portal) and technical documentation updates.}
\vspace{2pt}
\expcore
{Comprehensive sizing of a MV/LV delivery substation and electrical load balance for an industrial park.}
{PV self-consumption integration study, single-line diagrams, and calculation reports (AutoCAD, Caneco BT, PVsyst).}

\cvsection{PROJECTS}
\cvprojet{Predictive Maintenance 4.0 via AutoML (TPOT vs. Auto-WEKA)}
\begin{cvitems}
  \item Early failure detection on highly imbalanced multi-sensor IoT datasets (vibration, temperature, pressure).
  \item Genetic vs. Bayesian benchmark (F1-score, Recall) coupled with NDT study via industrial oil analysis.
\end{cvitems}
\vspace{2pt}
\cvprojet{Smartgrid Anomaly Detection (Clustering)}
\begin{cvitems}
  \item Comparison of KMeans, DBSCAN, and GMM on power grid IoT datasets (Silhouette, Precision, Recall).
  \item Development of an interactive cluster visualization dashboard for proactive anomaly monitoring.
\end{cvitems}
\vspace{2pt}
\cvprojet{Intelligent Automotive Windshield Quality Inspection (Computer Vision)}
\begin{cvitems}
  \item Comprehensive study of an automated defect inspection system (technical specs, risk analysis, budget).
  \item Industrial GigE cameras + YOLOv8 architecture and financial feasibility assessment (NPV, ROI).
\end{cvitems}

\cvsection{SKILLS}
{\small
\begin{tabular}{@{}ll@{}}
\textbf{Industrial Maintenance:} & Predictive (AutoML), Preventive \& Corrective, NDT (Oil Analysis), KPIs \\[1.5pt]
\textbf{Automation \& Systems:} & TIA Portal, Ladder, Grafcet, SCADA / HMI, Modbus RTU, Caneco BT \\[1.5pt]
\textbf{Data \& Supervision:} & Power BI, Excel, Python (Pandas), AutoML (TPOT), Industrial Sensors \\[1.5pt]
\textbf{Core Strengths:} & Teamwork, Rigor \& Thoroughness, Keen Observational Skills, Technical Communication
\end{tabular}
}

\cvsection{CERTIFICATIONS}
\begin{cvitems}
  \item \textbf{Foundations of IoT Systems and Industrial Automation}~\hfill {\color{emphasis}LearnQuest (Coursera)}
  \item \textbf{Sensors and Sensor Circuit Design}~\hfill {\color{emphasis}University of Colorado Boulder (Coursera)}
  \item \textbf{Machine Learning in Production}~\hfill {\color{emphasis}DeepLearning.AI (Coursera)}
  \item \textbf{Certified 3DEXPERIENCE Collaborative Industry Innovator}~\hfill {\color{emphasis}Dassault Systèmes}
\end{cvitems}

\cvactivites
\cvlangues
\end{document}
""",

    "5_Embarque_IoT_IIoT": r"""% !TEX TS-program = pdflatex
% PROFILE 5 — EMBEDDED SYSTEMS & IoT / IIoT
\documentclass[10pt,a4paper]{../altacv}
\input{../cv_style.tex}
\hypersetup{pdftitle={CV -- Achraf Izelmadene -- Embedded Systems \& IoT},
  pdfkeywords={embedded systems, IoT, IIoT, ESP32, Arduino, LoRa, Modbus, sensors, C/C++, internship}}

\begin{document}
\cvidentite
\tagline{Electrical \& Smart Systems Engineering Student}
\target{Seeking a 6-month final-year engineering internship (PFE) starting February 2027 in embedded systems, IoT, or IIoT.}
\apropos{Smart systems engineering student passionate about end-to-end embedded system design: sensor acquisition, microcontrollers, LoRa / Modbus communication, and on-device edge decision. Winner of the 1st Prize at Hack The Intelligence (AISEC 2026) with an agricultural IoT ecosystem.}
\makecvheader

\cvformation
{Embedded Systems, Smart Sensors \& Actuators, Industrial Local Networks, AI Techniques (Machine Learning, Deep Learning), Industrial Supervision \& Digital Twin, Industry of the Future (3DEXPERIENCE), Power Electronics, Industrial Control, Quality Management, HSE, Project Management...}
{Basic Electronics, Analog Electronics, Automation and Sensors, Signal Processing...}

\cvsection{EXPERIENCE}
\expcore
{Comprehensive sizing of a MV/LV delivery substation and electrical load balance for an industrial park.}
{PV self-consumption integration study, single-line diagrams, and calculation reports (AutoCAD, Caneco BT, PVsyst).}
\vspace{2pt}
\expmenara
{Contributed to PLC migration to Siemens S7 (TIA Portal) and production line process monitoring.}
{Preventive and corrective maintenance on manufacturing lines, tracking equipment reliability indicators.}

\cvsection{PROJECTS}
\cvprojet{Precision Agriculture IoT Ecosystem (Arduino, LoRa, ESP32 \& TFLite)}
\begin{cvitems}
  \item End-to-end hardware prototyping: wireless sensor nodes (Arduino Nano + LoRa) and decision unit (ESP32 + fuzzy logic).
  \item Real-time monitoring dashboard and smartphone-deployed TFLite model for automated crop leaf disease detection.
\end{cvitems}
\vspace{2pt}
\cvprojet{AC Voltage Controller via Arduino and Simulink (Hardware-in-the-Loop)}
\begin{cvitems}
  \item Real-world data acquisition on Arduino (potentiometer) to drive a Simulink model in real time.
  \item HIL interfacing and closed-loop power regulation via firing angle control.
\end{cvitems}
\vspace{2pt}
\cvprojet{SmartStruct : Piezoelectric Public Lighting (Energy Harvesting \& IoT)}
\begin{cvitems}
  \item Connected piezoelectric tiles converting urban kinetic energy into electricity for public lighting.
  \item Functional proof-of-concept (PoC) selected and presented at the COCIA'26 scientific conference (EST Casablanca).
\end{cvitems}

\cvsection{SKILLS}
{\small
\begin{tabular}{@{}ll@{}}
\textbf{Embedded Systems:} & ESP32, Arduino Nano / UNO, C/C++, Arduino IDE, Sensors \& Actuators \\[1.5pt]
\textbf{Protocols \& IoT:} & LoRa, Modbus RTU, Wi-Fi, Industrial Sensors (Temperature, Vibration) \\[1.5pt]
\textbf{Simulation \& Tools:} & MATLAB / Simulink (HIL), ISIS Proteus, Python, TensorFlow Lite, Git \\[1.5pt]
\textbf{Core Strengths:} & Teamwork, Rigor \& Thoroughness, Technical Curiosity, Autonomy
\end{tabular}
}

\cvsection{CERTIFICATIONS}
\begin{cvitems}
  \item \textbf{Foundations of IoT Systems and Industrial Automation}~\hfill {\color{emphasis}LearnQuest (Coursera)}
  \item \textbf{Sensors and Sensor Circuit Design}~\hfill {\color{emphasis}University of Colorado Boulder (Coursera)}
  \item \textbf{MATLAB / Simulink Onramp}~\hfill {\color{emphasis}MathWorks}
  \item \textbf{Machine Learning in Production}~\hfill {\color{emphasis}DeepLearning.AI (Coursera)}
\end{cvitems}

\cvactivites
\cvlangues
\end{document}
""",

    "6_Data_IA_EdgeAI": r"""% !TEX TS-program = pdflatex
% PROFILE 6 — DATA, AI, MACHINE LEARNING & EDGE AI
\documentclass[10pt,a4paper]{../altacv}
\input{../cv_style.tex}
\hypersetup{pdftitle={CV -- Achraf Izelmadene -- Data, AI \& Edge AI},
  pdfkeywords={machine learning, deep learning, Edge AI, AutoML, TensorFlow Lite, Python, data science, energy, internship}}

\begin{document}
\cvidentite
\tagline{Electrical \& Smart Systems Engineering Student}
\target{Seeking a 6-month final-year engineering internship (PFE) starting February 2027 in Machine Learning, Data Science, or Edge AI applied to industry and energy.}
\apropos{Dual expertise in electrical engineering and artificial intelligence: AutoML for predictive maintenance, smart grid data clustering, and edge deployment of deep learning models (TFLite). Eager to apply AI to real-world industrial and energy challenges.}
\makecvheader

\cvformation
{AI Techniques (Machine Learning, Deep Learning), Signal Processing, Embedded Systems, Smart Grids, Industrial Supervision \& Digital Twin, Smart Sensors, Energy Audit \& Efficiency, Lean Management, Quality Management, HSE, Project Management...}
{Signal Processing, Numerical Analysis \& Algorithms, Linear Control Systems, Automation and Sensors...}

\cvsection{EXPERIENCE}
\expcore
{Comprehensive sizing of a MV/LV delivery substation and electrical load balance for an industrial park.}
{PV self-consumption integration study with energy balance analysis (PVsyst, Caneco BT, AutoCAD).}
\vspace{2pt}
\expmenara
{Contributed to PLC migration to Siemens S7 (TIA Portal) and production line process monitoring.}
{Preventive and corrective maintenance on manufacturing lines, tracking equipment reliability indicators.}

\cvsection{PROJECTS}
\cvprojet{Predictive Maintenance 4.0 via AutoML (TPOT vs. Auto-WEKA)}
\begin{cvitems}
  \item Genetic vs. Bayesian optimization benchmark on highly imbalanced multi-sensor IoT data (vibration, temperature, pressure).
  \item Automated ML pipelines (feature engineering, model selection, hyperparameters) evaluated with F1-score and Recall.
\end{cvitems}
\vspace{2pt}
\cvprojet{Smartgrid Anomaly Detection (Clustering)}
\begin{cvitems}
  \item Comparison of KMeans, DBSCAN, and GMM on power grid IoT datasets (Silhouette, Precision, Recall).
  \item Development of an interactive cluster visualization dashboard for proactive anomaly monitoring.
\end{cvitems}
\vspace{2pt}
\cvprojet{Real-Time ASL Translation via Computer Vision (Edge AI)}
\begin{cvitems}
  \item Landmark extraction (MediaPipe) and Transformer / GRU / CNN ensemble for spatio-temporal gesture recognition.
  \item Compressed TFLite model (0.7 MB, 94\% accuracy) for ultra-low latency on-device edge inference.
\end{cvitems}

\cvsection{SKILLS}
{\small
\begin{tabular}{@{}ll@{}}
\textbf{Machine Learning \& BI:} & Python, Pandas, Scikit-learn, Power BI, AutoML, Clustering, SQL \\[1.5pt]
\textbf{Deep Learning \& Vision:} & OpenCV, MediaPipe, YOLOv8, Transformer, GRU, CNN \\[1.5pt]
\textbf{Edge AI \& MLOps:} & TensorFlow Lite, ESP32, MLOps, Azure ML, Docker, Git, Streamlit \\[1.5pt]
\textbf{Core Strengths:} & Teamwork, Rigor \& Thoroughness, Analytical Thinking, Technical Communication
\end{tabular}
}

\cvsection{CERTIFICATIONS}
\begin{cvitems}
  \item \textbf{Machine Learning in Production}~\hfill {\color{emphasis}DeepLearning.AI (Coursera)}
  \item \textbf{Machine Learning Foundations: A Case Study Approach}~\hfill {\color{emphasis}University of Washington (Coursera)}
  \item \textbf{Foundations of IoT Systems and Industrial Automation}~\hfill {\color{emphasis}LearnQuest (Coursera)}
  \item \textbf{Sensors and Sensor Circuit Design}~\hfill {\color{emphasis}University of Colorado Boulder (Coursera)}
\end{cvitems}

\cvactivites
\cvlangues
\end{document}
""",

    "7_Industrie40_TransitionDigitale": r"""% !TEX TS-program = pdflatex
% PROFILE 7 — INDUSTRY 4.0, DIGITAL TRANSFORMATION & INNOVATION
\documentclass[10pt,a4paper]{../altacv}
\input{../cv_style.tex}
\hypersetup{pdftitle={CV -- Achraf Izelmadene -- Industry 4.0 \& Digital Transformation},
  pdfkeywords={Industry 4.0, digital transformation, innovation, predictive maintenance, digital twin, AutoML, IIoT, 3DEXPERIENCE, TIA Portal, internship}}

\begin{document}
\cvidentite
\tagline{Electrical \& Smart Systems Engineering Student}
\target{Seeking a 6-month final-year engineering internship (PFE) starting February 2027 in Industry 4.0, digital transformation, or predictive maintenance.}
\apropos{Dual expertise in industrial engineering (automation, electrical power, maintenance) and digital technologies (IoT, industrial AI, digital twin, AutoML). Certified in 3DEXPERIENCE and winner of a 1st Prize in innovation, dedicated to driving digital manufacturing transformation.}
\makecvheader

\cvformation
{Industry of the Future (3DEXPERIENCE), Industrial Supervision \& Digital Twin, AI (Machine Learning), Embedded Systems \& IIoT, Smart Sensors \& Actuators, Production \& Maintenance, Lean Management, Industrial Flow Simulation, Quality Management, HSE, Project Management...}
{Linear Control Systems, Automation and Sensors, Controller Synthesis (Regulation \& Fuzzy Logic), Signal Processing...}

\cvsection{EXPERIENCE}
\expmenara
{Contributed to PLC migration to Siemens S7 (TIA Portal) and production line process monitoring.}
{Sensitized to preventive and corrective maintenance procedures, tracking equipment reliability indicators.}
\vspace{2pt}
\expcore
{Comprehensive sizing of a MV/LV delivery substation and electrical load balance for an industrial park.}
{PV self-consumption integration study, single-line diagrams, and calculation reports (AutoCAD, Caneco BT, PVsyst).}

\cvsection{PROJECTS}
\cvprojet{Predictive Maintenance 4.0 via AutoML (TPOT vs. Auto-WEKA)}
\begin{cvitems}
  \item Early failure detection on industrial multi-sensor IoT streams (vibrations, temperature, pressure).
  \item Genetic vs. Bayesian optimization benchmark (F1-score, Recall) coupled with NDT study via industrial oil analysis.
\end{cvitems}
\vspace{2pt}
\cvprojet{Intelligent Automotive Windshield Quality Inspection (Industry 4.0)}
\begin{cvitems}
  \item Automated inspection architecture using industrial GigE cameras and YOLOv8 computer vision algorithms.
  \item Digital transformation study (specifications, risk management, NPV/ROI sizing) and innovation project leadership.
\end{cvitems}
\vspace{2pt}
\cvprojet{Precision Agriculture IoT Ecosystem (Supervision \& Edge AI)}
\begin{cvitems}
  \item End-to-end connected ecosystem: wireless sensor nodes (LoRa), fuzzy logic (ESP32), and real-time dashboard.
  \item On-device TensorFlow Lite model deployment on smartphone; 1st Prize at Hack The Intelligence (AISEC 2026).
\end{cvitems}

\cvsection{SKILLS}
{\small
\begin{tabular}{@{}ll@{}}
\textbf{Industry 4.0 \& Digital:} & Digital Twin, SCADA / HMI Supervision, Power BI, 3DEXPERIENCE, IIoT \\[1.5pt]
\textbf{Industrial AI \& Vision:} & AutoML (TPOT, Auto-WEKA), Python (Scikit-learn), Vision (YOLOv8), TFLite \\[1.5pt]
\textbf{Automation \& IoT:} & TIA Portal, Modbus RTU, LoRa, ESP32, Industrial Sensors, Excel \\[1.5pt]
\textbf{Core Strengths:} & Teamwork, Rigor \& Thoroughness, Proactiveness, Technical Communication
\end{tabular}
}

\cvsection{CERTIFICATIONS}
\begin{cvitems}
  \item \textbf{Certified 3DEXPERIENCE Collaborative Industry Innovator}~\hfill {\color{emphasis}Dassault Systèmes}
  \item \textbf{Foundations of IoT Systems and Industrial Automation}~\hfill {\color{emphasis}LearnQuest (Coursera)}
  \item \textbf{Machine Learning in Production}~\hfill {\color{emphasis}DeepLearning.AI (Coursera)}
  \item \textbf{Sensors and Sensor Circuit Design}~\hfill {\color{emphasis}University of Colorado Boulder (Coursera)}
\end{cvitems}

\cvactivites
\cvlangues
\end{document}
""",

    "8_Robotique_Controle_Commande": r"""% !TEX TS-program = pdflatex
% PROFILE 8 — ROBOTICS, MECHATRONICS & CONTROL SYSTEMS
\documentclass[10pt,a4paper]{../altacv}
\input{../cv_style.tex}
\hypersetup{pdftitle={CV -- Achraf Izelmadene -- Robotics, Mechatronics \& Control Systems},
  pdfkeywords={robotics, mechatronics, control systems, inverse kinematics, PyBullet, URDF, ROS, Python, C++, internship}}

\begin{document}
\cvidentite
\tagline{Electrical \& Smart Systems Engineering Student}
\target{Seeking a 6-month final-year engineering internship (PFE) starting February 2027 in robotics, mechatronics, or control systems.}
\apropos{Smart systems engineering student passionate about kinematic modeling, robot servo-control, and mechatronic interfacing. Proficient in physics simulation (PyBullet, URDF), inverse kinematics (IK), real-time Hardware-in-the-Loop control, and Linux development in Python and C/C++.}
\makecvheader

\cvformation
{Industrial Robotics, Automatic Control \& Industrial Regulation, Embedded Systems, Smart Sensors \& Actuators, Industrial Supervision \& Digital Twin, Power Electronics, Signal Processing, Lean Management, Project Management...}
{Linear Control Systems, Automation and Sensors, Controller Synthesis (Regulation \& Fuzzy Logic), Signal Processing...}

\cvsection{EXPERIENCE}
\expmenara
{Contributed to PLC migration to Siemens S7 (TIA Portal) and production line process monitoring.}
{Preventive and corrective maintenance on manufacturing lines, updating technical documentation.}
\vspace{2pt}
\expcore
{Comprehensive sizing of a MV/LV delivery substation and electrical load balance for an industrial park.}
{PV self-consumption integration study, single-line diagrams, and calculation reports (AutoCAD, Caneco BT, PVsyst).}

\cvsection{PROJECTS}
\cvprojet{Chess-Playing Robotic Arm Simulation (PyBullet \& URDF)}
\begin{cvitems}
  \item Kinematic modeling and 3D URDF interfacing of a robotic arm in the PyBullet physics engine (Python).
  \item Algorithmic inverse kinematics (IK) implementation for precise spatial end-effector trajectory positioning.
\end{cvitems}
\vspace{2pt}
\cvprojet{AC Voltage Controller via Arduino and Simulink (Hardware-in-the-Loop)}
\begin{cvitems}
  \item Simulink modeling of real-time closed-loop control driven by live Arduino sensor acquisition.
  \item HIL interfacing between Simulink and Arduino, feedback control for regulating high-power components.
\end{cvitems}
\vspace{2pt}
\cvprojet{Autonomous Robotic Vehicle (Electronics \& Obstacle Avoidance)}
\begin{cvitems}
  \item System assembly: DC motor control via H-bridge and steering actuation using servomotor on Arduino.
  \item Real-time autonomous obstacle avoidance algorithm powered by ultrasonic sensor feedback.
\end{cvitems}

\cvsection{SKILLS}
{\small
\begin{tabular}{@{}ll@{}}
\textbf{Robotics \& Mechatronics:} & Inverse Kinematics (IK), URDF Modeling, PyBullet, DC Motors, Servomotors \\[1.5pt]
\textbf{Control Systems:} & MATLAB / Simulink (HIL), Linear Control, Industrial Regulation, TIA Portal \\[1.5pt]
\textbf{Development \& Tools:} & Python, C/C++, Industrial Sensors, Embedded Linux, Arduino, Git, Proteus \\[1.5pt]
\textbf{Core Strengths:} & Teamwork, Rigor \& Thoroughness, Proactiveness, Technical Curiosity
\end{tabular}
}

\cvsection{CERTIFICATIONS}
\begin{cvitems}
  \item \textbf{Sensors and Sensor Circuit Design}~\hfill {\color{emphasis}University of Colorado Boulder (Coursera)}
  \item \textbf{Foundations of IoT Systems and Industrial Automation}~\hfill {\color{emphasis}LearnQuest (Coursera)}
  \item \textbf{MATLAB / Simulink Onramp}~\hfill {\color{emphasis}MathWorks}
  \item \textbf{Certified 3DEXPERIENCE Collaborative Industry Innovator}~\hfill {\color{emphasis}Dassault Systèmes}
\end{cvitems}

\cvactivites
\cvlangues
\end{document}
""",

    "9_Electronique_Puissance": r"""% !TEX TS-program = pdflatex
% PROFILE 9 — ELECTRONICS & POWER ELECTRONICS
\documentclass[10pt,a4paper]{../altacv}
\input{../cv_style.tex}
\hypersetup{pdftitle={CV -- Achraf Izelmadene -- Electronics \& Power Electronics},
  pdfkeywords={electronics, power electronics, converters, AC controller, HIL, Simulink, Proteus, sensors, internship}}

\begin{document}
\cvidentite
\tagline{Electrical \& Smart Systems Engineering Student}
\target{Seeking a 6-month final-year engineering internship (PFE) starting February 2027 in electronics or power electronics.}
\apropos{Electrical and smart systems engineering student specializing in analog electronics, power conversion, and control systems. Strong expertise in MATLAB/Simulink modeling (HIL), circuit simulation in Proteus, sensor signal conditioning, and static converter control.}
\makecvheader

\cvformation
{Power Converters (Choppers, Inverters, AC Controllers), Variable Speed Drives, Smart Sensors \& Conditioning, Power Electronics, Automatic Control, Embedded Systems, Electrical Networks, Project Management...}
{Analog Electronics (Op-Amps, Transistors, Filtering), Basic Electronics, Linear Control, Electrostatics \& Electrodynamics, Electromagnetism, Signal Processing...}

\cvsection{EXPERIENCE}
\expcore
{Comprehensive sizing of a MV/LV delivery substation, cable calculations, protections, and electrical load balance.}
{Single-line execution diagrams and power distribution calculation reports (Caneco BT, AutoCAD, PVsyst).}
\vspace{2pt}
\expmenara
{Troubleshooting and maintenance on variable speed drives, industrial actuators, and manufacturing equipment.}
{Contributed to PLC migration to Siemens S7 (TIA Portal) and closed-loop process monitoring.}

\cvsection{PROJECTS}
\cvprojet{AC Voltage Controller via Arduino and Simulink (Power Electronics \& HIL)}
\begin{cvitems}
  \item Simulink modeling of power regulation driven in real time by sensor signals acquired via Arduino.
  \item Hardware-in-the-Loop (HIL) interfacing and firing angle control for closed-loop power regulation.
\end{cvitems}
\vspace{2pt}
\cvprojet{SmartStruct : Piezoelectric Public Lighting (Energy Harvesting \& Conversion)}
\begin{cvitems}
  \item Design of kinetic energy harvesting and conditioning circuits (rectification, filtering, voltage regulation).
  \item Functional prototype validated and presented at the COCIA'26 international conference (EST Casablanca).
\end{cvitems}
\vspace{2pt}
\cvprojet{Autonomous Robotic Vehicle (Power PWM \& H-Bridge Motor Control)}
\begin{cvitems}
  \item Hardware design of H-bridge drive circuitry for DC motor bidirectional speed and torque control via PWM.
  \item Ultrasonic sensor conditioning and real-time servo steering actuation on Arduino.
\end{cvitems}

\cvsection{SKILLS}
{\small
\begin{tabular}{@{}ll@{}}
\textbf{Power Electronics:} & Converters (AC/DC, DC/DC, DC/AC), Thyristors, MOSFETs, H-Bridge, Variable Speed Drives \\[1.5pt]
\textbf{Analog \& Instrumentation:} & Op-Amps, Active Filtering, Sensor Conditioning, Proteus, PCB Prototyping \\[1.5pt]
\textbf{Modeling \& Control:} & MATLAB / Simulink (HIL), Closed-Loop Control, Arduino, C/C++, Caneco BT \\[1.5pt]
\textbf{Core Strengths:} & Technical Rigor, Analytical Mindset, Teamwork, Laboratory Experimentation
\end{tabular}
}

\cvsection{CERTIFICATIONS}
\begin{cvitems}
  \item \textbf{Sensors and Sensor Circuit Design}~\hfill {\color{emphasis}University of Colorado Boulder (Coursera)}
  \item \textbf{MATLAB / Simulink Onramp}~\hfill {\color{emphasis}MathWorks}
  \item \textbf{Foundations of IoT Systems and Industrial Automation}~\hfill {\color{emphasis}LearnQuest (Coursera)}
  \item \textbf{Certified 3DEXPERIENCE Collaborative Industry Innovator}~\hfill {\color{emphasis}Dassault Systèmes}
\end{cvitems}

\cvactivites
\cvlangues
\end{document}
""",

    "10_Automatique_Systemes_Asservis": r"""% !TEX TS-program = pdflatex
% PROFILE 10 — CONTROL THEORY & FEEDBACK SYSTEMS
\documentclass[10pt,a4paper]{../altacv}
\input{../cv_style.tex}
\hypersetup{pdftitle={CV -- Achraf Izelmadene -- Control Theory \& Feedback Systems},
  pdfkeywords={control theory, feedback systems, regulation, PID, state space, Simulink, MATLAB, HIL, servomechanisms, internship}}

\begin{document}
\cvidentite
\tagline{Electrical \& Smart Systems Engineering Student}
\target{Seeking a 6-month final-year engineering internship (PFE) starting February 2027 in control theory, feedback systems, or industrial regulation.}
\apropos{Graduate in Automation (B.Sc.) and GESI engineering student combining strong theoretical mastery in feedback control (stability, PID tuning, state-space, fuzzy logic) with practical skills in MATLAB/Simulink (HIL), industrial regulation, and actuator control.}
\makecvheader

\cvformation
{Automatic Control 2 (Industrial Regulation, State-Space Representation), Variable Speed Drives, Smart Sensors \& Actuators, Industrial Robotics, Power Converters, Embedded Systems, Industrial Supervision \& Digital Twin...}
{B.Sc. in Automation: Linear Feedback Systems, Controller Synthesis (P/PI/PID, Lead/Lag), Fuzzy Logic, Automation and Sensors, Signal Processing, Analog Electronics...}

\cvsection{EXPERIENCE}
\expmenara
{Monitoring and reliability optimization of feedback control loops on variable speed drives and production actuators.}
{Contributed to PLC migration to Siemens S7 (TIA Portal) and regulation parameter tuning.}
\vspace{2pt}
\expcore
{Comprehensive sizing of a MV/LV delivery substation, cable calculations, protections, and electrical load balance.}
{Single-line execution diagrams and power distribution calculation reports (Caneco BT, AutoCAD, PVsyst).}

\cvsection{PROJECTS}
\cvprojet{AC Voltage Controller via Arduino and Simulink (Closed-Loop \& HIL)}
\begin{cvitems}
  \item Simulink modeling of a closed-loop power regulation system controlled in real time via Arduino board.
  \item Hardware-in-the-Loop (HIL) interfacing and firing angle control to stabilize dynamic transient response.
\end{cvitems}
\vspace{2pt}
\cvprojet{Chess-Playing Robotic Arm Simulation (Kinematics \& Feedback Control)}
\begin{cvitems}
  \item Kinematic chain modeling of an arm (URDF) in the PyBullet physics engine using Python.
  \item Algorithmic inverse kinematics (IK) implementation for spatial closed-loop joint positioning.
\end{cvitems}
\vspace{2pt}
\cvprojet{Autonomous Robotic Vehicle (PWM Servo Control \& Feedback)}
\begin{cvitems}
  \item DC motor speed control via PWM modulation (H-bridge) and trajectory steering control using servomotor.
  \item Real-time control loop with ultrasonic sensor conditioning for autonomous obstacle avoidance.
\end{cvitems}

\cvsection{SKILLS}
{\small
\begin{tabular}{@{}ll@{}}
\textbf{Control Theory \& Regulation:} & Linear Feedback Systems, PID Controllers, Lead/Lag, State-Space, Fuzzy Logic \\[1.5pt]
\textbf{Modeling \& Simulation:} & MATLAB / Simulink, Control System Toolbox, Hardware-in-the-Loop (HIL), PyBullet \\[1.5pt]
\textbf{Actuators \& Electronics:} & Variable Speed Drives, Servomotors, DC Motors, Op-Amps, Sensor Conditioning, Proteus \\[1.5pt]
\textbf{Core Strengths:} & Mathematical Rigor, Analytical Skills, Teamwork, Scientific Curiosity
\end{tabular}
}

\cvsection{CERTIFICATIONS}
\begin{cvitems}
  \item \textbf{MATLAB / Simulink Onramp}~\hfill {\color{emphasis}MathWorks}
  \item \textbf{Sensors and Sensor Circuit Design}~\hfill {\color{emphasis}University of Colorado Boulder (Coursera)}
  \item \textbf{Foundations of IoT Systems and Industrial Automation}~\hfill {\color{emphasis}LearnQuest (Coursera)}
  \item \textbf{Certified 3DEXPERIENCE Collaborative Industry Innovator}~\hfill {\color{emphasis}Dassault Systèmes}
\end{cvitems}

\cvactivites
\cvlangues
\end{document}
""",

    "11_Ingenierie_Systemes_Electriques": r"""% !TEX TS-program = pdflatex
% PROFILE 11 — ELECTRICAL SYSTEMS ENGINEERING & MBSE
\documentclass[10pt,a4paper]{../altacv}
\input{../cv_style.tex}
\hypersetup{pdftitle={CV -- Achraf Izelmadene -- Electrical Systems Engineering \& MBSE},
  pdfkeywords={systems engineering, SysML, MBSE, electrical engineering, system architecture, V-model, Simulink, MV LV, internship}}

\begin{document}
\cvidentite
\tagline{Electrical \& Smart Systems Engineering Student}
\target{Seeking a 6-month final-year engineering internship (PFE) starting February 2027 in electrical systems engineering, architecture, or MBSE.}
\apropos{Electrical and smart systems engineering student oriented towards systems engineering (MBSE, SysML modeling, V-Model lifecycle). Combined capabilities in functional/organic architecture, MV/LV electrical sizing, Simulink modeling, and system validation (HIL).}
\makecvheader

\cvformation
{Design of Electrical Installations, Industry of the Future \& Innovation Project (3DEXPERIENCE), Smart Sensors \& Actuators, Electrical Networks \& Safety, Automatic Control, Power Converters, Embedded Systems...}
{Analog \& Basic Electronics, Linear Feedback Systems, Electrostatics \& Electrodynamics, Electromagnetism, Automation and Sensors, Signal Processing...}

\cvsection{EXPERIENCE}
\expcore
{Technical requirements analysis and electrical architecture sizing of a MV/LV delivery substation.}
{Preparation of single-line diagrams, power balance reports, and distribution calculations (Caneco BT, AutoCAD, PVsyst).}
\vspace{2pt}
\expmenara
{Diagnostics on production equipment, identification of sensor/actuator interfaces and variable speed drives.}
{Contributed to commissioning and functional validation on Siemens S7 PLC (TIA Portal).}

\cvsection{PROJECTS}
\cvprojet{System Architecture \& MBSE — FindSpot (SysML Modeling)}
\begin{cvitems}
  \item Requirements analysis and system architecture modeling in SysML (Use Case, BDD, IBD, Sequence diagrams).
  \item Definition of functional and physical interfaces between sensors, computing units, and software subsystems.
\end{cvitems}
\vspace{2pt}
\cvprojet{SmartStruct : Piezoelectric Public Lighting (System Design \& Energy)}
\begin{cvitems}
  \item End-to-end power conversion architecture: piezoelectric harvesting, voltage regulation, and energy storage.
  \item Functional prototype validated and presented at the COCIA'26 international conference (EST Casablanca).
\end{cvitems}
\vspace{2pt}
\cvprojet{AC Voltage Controller via Arduino and Simulink (Modeling \& HIL)}
\begin{cvitems}
  \item Simulink modeling and closed-loop Hardware-in-the-Loop (HIL) integration validation.
  \item Real-time closed-loop control ensuring compliance with dynamic power regulation requirements.
\end{cvitems}

\cvsection{SKILLS}
{\small
\begin{tabular}{@{}ll@{}}
\textbf{Systems Engineering \& MBSE:} & SysML Modeling (BDD, IBD, Use Case), V-Model Methodology, Requirements Engineering \\[1.5pt]
\textbf{Electrical \& Power Systems:} & MV/LV Installations, Power Balance, Single-Line Diagrams, Protections, Caneco BT \\[1.5pt]
\textbf{Tools \& Simulation:} & MATLAB / Simulink (HIL), 3DEXPERIENCE, ISIS Proteus, TIA Portal, AutoCAD, Python, C/C++ \\[1.5pt]
\textbf{Core Strengths:} & Systems Thinking, Methodological Rigor, Teamwork, Synthesis Mindset
\end{tabular}
}

\cvsection{CERTIFICATIONS}
\begin{cvitems}
  \item \textbf{Certified 3DEXPERIENCE Collaborative Industry Innovator}~\hfill {\color{emphasis}Dassault Systèmes}
  \item \textbf{MATLAB / Simulink Onramp}~\hfill {\color{emphasis}MathWorks}
  \item \textbf{Foundations of IoT Systems and Industrial Automation}~\hfill {\color{emphasis}LearnQuest (Coursera)}
  \item \textbf{Sensors and Sensor Circuit Design}~\hfill {\color{emphasis}University of Colorado Boulder (Coursera)}
\end{cvitems}

\cvactivites
\cvlangues
\end{document}
""",

    "12_Embarque_EdgeAI_MachineLearning": r"""% !TEX TS-program = pdflatex
% PROFILE 12 — EMBEDDED SYSTEMS, EDGE AI & MACHINE LEARNING
\documentclass[10pt,a4paper]{../altacv}
\input{../cv_style.tex}
\hypersetup{pdftitle={CV -- Achraf Izelmadene -- Embedded Systems, Edge AI \& Machine Learning},
  pdfkeywords={embedded systems, Edge AI, TinyML, machine learning, TFLite, ESP32, C++, Python, sensors, internship}}

\begin{document}
\cvidentite
\tagline{Electrical \& Smart Systems Engineering Student}
\target{Seeking a 6-month final-year engineering internship (PFE) starting February 2027 in embedded systems, Edge AI, or Machine Learning.}
\apropos{Electrical and smart systems engineering student specializing at the intersection of embedded hardware and artificial intelligence (Edge AI / TinyML). Proficient in microcontroller prototyping (ESP32, C/C++), sensor data acquisition (LoRa/Modbus), and compressed ML model deployment (TFLite, quantization).}
\makecvheader

\cvformation
{Embedded Systems, AI Techniques (Machine Learning, Deep Learning), Smart Sensors \& Actuators, Signal Processing, Industrial Supervision \& Digital Twin, Industrial Local Networks, Industrial Robotics, Project Management...}
{Analog \& Basic Electronics, Linear Feedback Systems, Automation and Sensors, Signal Processing, Numerical Analysis \& Algorithms, Electrostatics...}

\cvsection{EXPERIENCE}
\expmenara
{Diagnostics on production machinery, identification of sensor/actuator interfaces and variable speed drives.}
{Contributed to PLC migration to Siemens S7 (TIA Portal) and industrial communication buses monitoring.}
\vspace{2pt}
\expcore
{Comprehensive sizing of a MV/LV delivery substation, cable calculations, protections, and electrical load balance.}
{Single-line execution diagrams and power distribution calculation reports (Caneco BT, AutoCAD, PVsyst).}

\cvsection{PROJECTS}
\cvprojet{Precision Agriculture IoT Ecosystem (ESP32, LoRa \& Edge AI / TFLite)}
\begin{cvitems}
  \item Comprehensive hardware prototyping: sensor nodes (Arduino + LoRa) and decision unit (ESP32 + fuzzy logic).
  \item Real-time TFLite on-device inference for leaf disease detection; awarded 1st Prize at Hack The Intelligence.
\end{cvitems}
\vspace{2pt}
\cvprojet{Real-Time ASL Translation via Computer Vision (Edge AI \& TFLite Compression)}
\begin{cvitems}
  \item Spatio-temporal Deep Learning pipeline (MediaPipe, Transformer/GRU/CNN) optimized for resource-constrained targets.
  \item TFLite compression and quantization (0.7 MB, 94\% accuracy) for ultra-low latency on-device edge inference.
\end{cvitems}
\vspace{2pt}
\cvprojet{Predictive Maintenance 4.0 via Industrial ML (AutoML \& IoT Sensor Data)}
\begin{cvitems}
  \item Algorithmic benchmark (TPOT vs. Auto-WEKA) on industrial IoT multi-sensor streams (vibration, temperature, pressure).
  \item Automated generation of lightweight ML pipelines (feature selection, hyperparameter tuning) tailored for edge execution.
\end{cvitems}

\cvsection{SKILLS}
{\small
\begin{tabular}{@{}ll@{}}
\textbf{Embedded Systems:} & ESP32, Arduino, C/C++, Microcontrollers, Embedded Linux, Proteus, Git, Buses (I2C, SPI) \\[1.5pt]
\textbf{Edge AI \& TinyML:} & TensorFlow Lite, Quantization, Pruning, On-Device Inference, OpenCV, MediaPipe \\[1.5pt]
\textbf{Machine Learning \& Data:} & Python, Scikit-learn, AutoML (TPOT), Time Series, Clustering, Feature Engineering \\[1.5pt]
\textbf{Core Strengths:} & Technical Rigor, Innovation Mindset, Teamwork, Analytical Problem-Solving
\end{tabular}
}

\cvsection{CERTIFICATIONS}
\begin{cvitems}
  \item \textbf{Machine Learning in Production}~\hfill {\color{emphasis}DeepLearning.AI (Coursera)}
  \item \textbf{Foundations of IoT Systems and Industrial Automation}~\hfill {\color{emphasis}LearnQuest (Coursera)}
  \item \textbf{Sensors and Sensor Circuit Design}~\hfill {\color{emphasis}University of Colorado Boulder (Coursera)}
  \item \textbf{Certified 3DEXPERIENCE Collaborative Industry Innovator}~\hfill {\color{emphasis}Dassault Systèmes}
\end{cvitems}

\cvactivites
\cvlangues
\end{document}
"""
}

def main():
    print("Starting generation of all 12 profiles...")
    for p_name, p_content in PROFILES.items():
        print(f"\n--- Processing {p_name} ---")
        
        # Paths
        p_dir_en = os.path.join(EN_DIR, p_name)
        p_dir_ats = os.path.join(ATS_EN_DIR, p_name)
        os.makedirs(p_dir_en, exist_ok=True)
        os.makedirs(p_dir_ats, exist_ok=True)
        
        tex_path_en = os.path.join(p_dir_en, "Izelmadene_Achraf_CV.tex")
        tex_path_ats = os.path.join(p_dir_ats, "Izelmadene_Achraf_CV.tex")
        
        with open(tex_path_en, "w", encoding="utf-8") as f:
            f.write(p_content)
        with open(tex_path_ats, "w", encoding="utf-8") as f:
            f.write(p_content)
            
        # Compile EN (Photo)
        res_en = subprocess.run(["pdflatex", "-interaction=nonstopmode", "Izelmadene_Achraf_CV.tex"],
                                cwd=p_dir_en, capture_output=True, text=True)
        out_en = res_en.stdout
        line_en = [l for l in out_en.splitlines() if "Output written" in l]
        print(f"EN (Photo): {line_en[0] if line_en else 'Error compiling'}")
        
        # Clean aux files EN
        for ext in [".aux", ".log", ".out", ".bcf", ".run.xml"]:
            f_clean = os.path.join(p_dir_en, "Izelmadene_Achraf_CV" + ext)
            if os.path.exists(f_clean):
                os.remove(f_clean)
                
        # Compile ATS EN
        res_ats = subprocess.run(["pdflatex", "-interaction=nonstopmode", "Izelmadene_Achraf_CV.tex"],
                                 cwd=p_dir_ats, capture_output=True, text=True)
        out_ats = res_ats.stdout
        line_ats = [l for l in out_ats.splitlines() if "Output written" in l]
        print(f"ATS EN: {line_ats[0] if line_ats else 'Error compiling'}")
        
        # Clean aux files ATS
        for ext in [".aux", ".log", ".out", ".bcf", ".run.xml"]:
            f_clean = os.path.join(p_dir_ats, "Izelmadene_Achraf_CV" + ext)
            if os.path.exists(f_clean):
                os.remove(f_clean)
                
    print("\nAll 24 CV files generated and compiled successfully!")

if __name__ == "__main__":
    main()

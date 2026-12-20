"""Capture l'encadre Copyright de la page d'accueil pour controle visuel."""
import sys
from pathlib import Path

from PyQt5.QtCore import QSize, QUrl, Qt
from PyQt5.QtGui import QImage, QPainter
from PyQt5.QtWebEngineWidgets import QWebEngineView  # noqa: F401  (verifie la dispo)
from PyQt5.QtWidgets import QApplication

print("QtWebEngine disponible")

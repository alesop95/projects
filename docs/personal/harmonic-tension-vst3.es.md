# harmonic-tension-vst3

Plugin VST3 que convierte la tensión armónica del MIDI en control de luces.

- **Repositorio**: [alesop95/harmonic-tension-vst3](https://github.com/alesop95/harmonic-tension-vst3)
- **Tecnologías**: C++, JUCE, VST3
- **Periodo**: 03/2019 - 08/2019, finalizado

Prototipo funcional de plugin VST3 en C++ sobre JUCE que analiza en tiempo real el MIDI de entrada y convierte la armonía en una señal de control para las luces del escenario en lugar de para el sonido. Implementa el Spiral Array Model de Elaine Chew, una representación geométrica de la armonía tonal: a partir de las notas tocadas y de su duración calcula la tensión armónica, el diámetro de la nube y el tensile strain, y estima la tonalidad actual como el punto de la espiral más cercano al centro de efecto de las notas.

El sistema se probó en directo en el festival de música electrónica Festivalle, en el Valle de los Templos, en agosto de 2019, con la tensión asignada al brillo y a los patrones de las luces ([vídeo de la demo](https://www.youtube.com/watch?v=wB-U9s4ASQo)). El [documento sobre el modelo](https://drive.proton.me/urls/KHMJ76J6RR#cSM_oJpX6Ky4) describe la geometría y el caso de uso con más detalle.

El proyecto se desarrolló como estudiantes, en colaboración con [Simone Priori](https://www.linkedin.com/in/simone-priori-b8669611a/).

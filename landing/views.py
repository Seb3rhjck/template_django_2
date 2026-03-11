from django.shortcuts import render

def hospitality_landing_view(request):
    """
    Renderiza la landing page Neo Symmetry Abstract - Hospitality Edition.
    Secciones: Catering, Restaurantes, Eventos Familiares.
    """
    context = {
        'page_title': 'NEO SYMMETRY HOSPITALITY',
        'version': '1.0.0',
        
        'hero': {
            'subtitle': 'Experiencias Gastronómicas con Equilibrio Geométrico',
            'cta_text': 'RESERVAR EXPERIENCIA',
            'cta_link': '#servicios'
        },
        
        'services': {
            'title': 'SERVICIOS',
            'description': 'Cada evento es un patrón único. Diseñamos experiencias culinarias bajo la filosofía de simetría abstracta y precisión artesanal.',
            'items': [
                {
                    'icon': '🍽️',
                    'title': 'Catering Premium',
                    'desc': 'Menús personalizados para eventos corporativos y sociales. Presentación geométrica, sabor equilibrado.'
                },
                {
                    'icon': '🏛️',
                    'title': 'Restaurantes',
                    'desc': 'Consultoría de diseño de menú y experiencia de comensal. Armonía entre presentación, sabor y ambiente.'
                },
                {
                    'icon': '🎉',
                    'title': 'Eventos Familiares',
                    'desc': 'Bodas, celebraciones y reuniones íntimas. Cada detalle sigue un patrón de elegancia simétrica.'
                },
                {
                    'icon': '🎨',
                    'title': 'Diseño de Experiencia',
                    'desc': 'Integración de ambientación, música y gastronomía bajo principios de Neo Symmetry Abstract.'
                }
            ]
        },
        
        'gallery': {
            'title': 'PATRONES CULINARIOS',
            'items': [
                {'img_alt': 'Mandala de especias', 'caption': 'Geometría de sabores'},
                {'img_alt': 'Presentación simétrica', 'caption': 'Equilibrio visual'},
                {'img_alt': 'Ambientación árabe', 'caption': 'Atmósfera inmersiva'},
                {'img_alt': 'Detalle artesanal', 'caption': 'Precisión en cada elemento'}
            ]
        },
        
        'testimonials': {
            'title': 'EXPERIENCIAS VERIFICADAS',
            'items': [
                {
                    'client': 'Evento Corporativo',
                    'text': 'La presentación geométrica de los platos generó una experiencia memorable para nuestros invitados.'
                },
                {
                    'client': 'Boda Familiar',
                    'text': 'Cada detalle seguía un patrón de elegancia. La simetría no fue solo visual, fue sensorial.'
                }
            ]
        },
        
        'contact': {
            'title': 'INICIAR PROYECTO',
            'email': 'eventos@neosymmetry.dev',
            'phone': '+57 300 000 0000',
            'location': 'Servicios en Colombia y remoto',
            'cta': 'SOLICITAR COTIZACIÓN'
        }
    }
    return render(request, 'landing/index.html', context)
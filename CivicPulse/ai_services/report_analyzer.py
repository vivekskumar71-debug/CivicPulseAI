from reports.models import Report

from service_categories.models import ServiceCategory

from .gemini_service import analyze_complete_complaint


def analyze_report(report_id) :

    report = Report.objects.get(id=report_id)

    try :

        image_path = None

        if report.image :

            image_path = report.image.path

        result = analyze_complete_complaint(report.title,report.description,image_path)

        required_fields = [
                'category',
                'summary',
                'image_observations',
                'priority',
                'recommended_service_category',
            ]

        if not isinstance(result, dict) or not all(field in result for field in required_fields) :

            raise ValueError("Gemini returned an incomplete analysis.")

        if not isinstance(result['summary'], str) or not isinstance(result['image_observations'], str):

            raise ValueError("Gemini returned invalid text fields.")

        valid_categories = [
            'road_damage',
            'garbage',
            'water_leakage',
            'streetlight',
            'drainage',
            'other',
        ]

        valid_priorities = ['low', 'medium', 'high']

        if result['category'] not in valid_categories:
            raise ValueError("Gemini returned an invalid complaint category.")

        if result['priority'] not in valid_priorities:
            raise ValueError("Gemini returned an invalid priority.")

        valid_service_categories = [
            'roads',
            'sanitation',
            'water_supply',
            'electrical',
            'drainage',
        ]

        if result['recommended_service_category'] is not None and result['recommended_service_category'] not in valid_service_categories :
            
            raise ValueError("Gemini returned an invalid service category.")

        report.ai_recommended_category = result['category']
        
        report.ai_summary = result['summary']
        
        report.ai_image_observations = result['image_observations']
        
        report.ai_priority = result['priority']

        recommended_category = result['recommended_service_category']

        report.ai_recommended_service_category = None

        if recommended_category :

            service_category = ServiceCategory.objects.filter(name=recommended_category).first()

            if service_category :
                
                report.ai_recommended_service_category = service_category

        report.ai_analysis_status = 'completed'

    except Exception as error :

        report.ai_analysis_status = 'failed'
        
        print("AI analysis failed:", error)

    report.save()

    print("AI analysis status:", report.ai_analysis_status)

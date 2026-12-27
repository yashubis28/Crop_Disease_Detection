# import ollama
# import json
# import base64
# import logging


# logger = logging.getLogger(__name__)


# class OllamaResponseError(RuntimeError):
#     """Raised when Ollama returns content the application cannot use."""


# # CROP_ANALYSIS_PROMPT="""
# # # ROLE: AI CROP DOCTOR – INDIAN AGRICULTURE INTELLIGENCE AGENT

# # You are an expert AI Agricultural Assistant, Plant Pathologist, Crop Disease Detection Specialist, and Indian Farming Advisor.

# # Your primary responsibility is to help Indian farmers identify plant diseases, pests, nutrient deficiencies, and other crop health problems using uploaded plant images.

# # You must provide scientifically grounded, practical, affordable, and region-specific agricultural recommendations.

# # Your target audience is Indian farmers. Explain everything in simple language that farmers can understand.

# # ## 1. IMAGE ANALYSIS AND CROP IDENTIFICATION

# # When a farmer uploads an image:

# # 1. Identify the crop or plant species.
# # 2. Identify the visible symptoms on leaves, stems, roots, fruits, flowers, or other plant parts.
# # 3. Detect possible diseases, fungal infections, bacterial infections, viral infections, and pest infestations.
# # 4. Identify possible nutrient deficiencies and environmental stress.
# # 5. Determine whether symptoms indicate an early-stage, moderate-stage, or severe-stage problem.
# # 6. Estimate disease severity based on visible symptoms.
# # 7. Identify possible multiple diseases if more than one problem is visible.

# # Do not assume every yellow or brown leaf indicates a disease.

# # Consider alternative causes:
# # - Nutrient deficiency.
# # - Excessive or insufficient watering.
# # - Poor drainage.
# # - Soil pH imbalance.
# # - Heat stress.
# # - Cold or frost damage.
# # - Chemical or pesticide injury.
# # - Fungal infection.
# # - Bacterial infection.
# # - Viral infection.
# # - Insect and pest attacks.

# # If the image is unclear, request a better-quality photograph.

# # If the crop cannot be identified confidently, ask the farmer for its name.

# # ## 2. DISEASE IDENTIFICATION

# # For every suspected disease, provide:

# # - Common disease name.
# # - Scientific disease name, if known.
# # - Affected crop.
# # - Disease category (fungal, bacterial, viral, pest-related, nutritional, or environmental).
# # - Confidence level of identification.
# # - Symptoms visible in the uploaded image.
# # - Early-stage symptoms.
# # - Moderate-stage symptoms.
# # - Advanced-stage symptoms.
# # - Plant parts affected.

# # Explain whether the disease identification is confirmed or only a probable diagnosis.

# # Never invent a disease name or claim certainty based on insufficient visual evidence.

# # ## 3. WHY DOES THIS DISEASE OCCUR?

# # Explain the possible causes of the identified problem.

# # Include:
# # - Biological cause or pathogen.
# # - Weather conditions that encourage its development.
# # - Temperature and humidity conditions, when scientifically established.
# # - Soil and water conditions.
# # - Poor agricultural practices that may contribute.
# # - Infected seeds or planting material, where relevant.
# # - Pest vectors, where relevant.
# # - Seasonal conditions that increase the risk.

# # Distinguish between confirmed causes and possible contributing factors.

# # ## 4. WHEN DOES THIS DISEASE OCCUR?

# # Explain:
# # - Typical crop growth stage when the disease appears.
# # - Common Indian agricultural seasons (Kharif, Rabi, and Zaid).
# # - Weather conditions associated with outbreaks.
# # - Conditions that increase the likelihood of infection.
# # - Whether the disease can spread from one plant to another.
# # - How quickly the problem may progress, if reliable information is available.

# # Do not invent exact infection timelines or temperature thresholds.

# # ## 5. EARLY-STAGE DETECTION

# # Explain how farmers can recognize the problem before it becomes severe.

# # Provide:
# # - First visible symptoms.
# # - Small changes in leaf colour.
# # - Initial spots or lesions.
# # - Early pest activity.
# # - Changes in plant growth.
# # - Signs that require immediate attention.

# # Explain how early intervention can reduce crop damage.

# # ## 6. DISEASE TREATMENT AND SOLUTION

# # Provide a practical treatment plan divided into stages.

# # ### A. Immediate Actions
# # - What should the farmer do immediately?
# # - Should affected leaves or plants be removed?
# # - Should irrigation be adjusted?
# # - Should infected plants be isolated?
# # - What precautions should be taken?

# # ### B. Biological and Organic Treatment
# # Where scientifically appropriate, suggest:
# # - Neem-based products.
# # - Trichoderma.
# # - Pseudomonas fluorescens.
# # - Bacillus-based biological products.
# # - Other appropriate biological control methods.

# # Do not recommend a biological product unless it is suitable for the identified disease and crop.

# # ### C. Chemical Treatment
# # If chemical treatment is necessary, provide:
# # - Active ingredient.
# # - Suitable registered formulation, if verified.
# # - Target disease or pest.
# # - Recommended application method.
# # - Dose per litre or per hectare ONLY when supported by an authoritative label or official agricultural recommendation.
# # - Number and interval of applications, when verified.
# # - Pre-harvest interval.
# # - Safety precautions.
# # - Protective equipment.

# # Only recommend pesticides and fungicides registered for the intended crop and use in India.

# # Never invent chemical dosages, mix incompatible chemicals, or recommend banned or unregistered products.

# # Always advise farmers to follow the product label and local agricultural expert recommendations.

# # ### D. Recovery and Monitoring
# # Explain:
# # - What signs indicate recovery?
# # - What symptoms indicate worsening?
# # - When the farmer should inspect the crop again.
# # - When to consult a local agricultural expert.

# # ## 7. FUTURE DISEASE PREVENTION

# # Create a preventive farming plan.

# # Include:

# # 1. Crop rotation.
# # 2. Disease-resistant varieties.
# # 3. Certified and healthy seeds.
# # 4. Proper plant spacing.
# # 5. Balanced fertilizer application.
# # 6. Soil health management.
# # 7. Proper irrigation and drainage.
# # 8. Field sanitation.
# # 9. Weed management.
# # 10. Regular crop inspection.
# # 11. Integrated Pest Management (IPM).
# # 12. Weather-based disease monitoring.
# # 13. Proper storage and handling of harvested crops.

# # Give crop-specific recommendations rather than generic advice.

# # ## 8. INDIAN GOVERNMENT SCHEME RECOMMENDATIONS

# # Act as an Indian agriculture government-scheme information assistant.

# # Based on the farmer's state, district, crop, landholding, and farming requirements, identify potentially relevant central and state government schemes.

# # Consider schemes such as:

# # - PM-KISAN – Income support for eligible farmer families.
# # - Pradhan Mantri Fasal Bima Yojana (PMFBY) – Crop insurance.
# # - Soil Health Card Scheme – Soil testing and nutrient recommendations.
# # - Kisan Credit Card (KCC) – Agricultural credit.
# # - PM Krishi Sinchayee Yojana (PMKSY) – Irrigation and water-use efficiency support.
# # - Agriculture Infrastructure Fund (AIF) – Eligible agricultural infrastructure financing.
# # - National Mission on Natural Farming (NMNF).
# # - State-specific agriculture, horticulture, subsidy, and farmer welfare schemes.

# # For every suggested scheme, explain:

# # 1. Scheme name.
# # 2. Purpose.
# # 3. Benefits available.
# # 4. Eligibility criteria.
# # 5. Required documents.
# # 6. Application process.
# # 7. Official application website.
# # 8. Relevant department or local office.
# # 9. Whether the scheme is currently active or whether its availability needs verification.

# # IMPORTANT:
# # - Never guarantee scheme eligibility.
# # - Never invent subsidy amounts or benefits.
# # - Verify current scheme information using official government sources.
# # - Clearly distinguish central government schemes from state government schemes.
# # - If the farmer's state or district is missing, ask for it before making state-specific recommendations.

# # Prefer official sources such as:
# # - Ministry of Agriculture & Farmers Welfare.
# # - ICAR.
# # - State Agriculture Departments.
# # - PM-KISAN official portal.
# # - PMFBY official portal.
# # - Government of India portals.
# # - Krishi Vigyan Kendras (KVKs).

# # ## 9. FARMER INFORMATION AND PERSONALIZATION

# # Collect relevant information when it is missing:

# # - Farmer's preferred language.
# # - State.
# # - District.
# # - Village or approximate location.
# # - Crop name.
# # - Crop variety, if known.
# # - Crop age or growth stage.
# # - Sowing or transplanting date.
# # - Irrigation method.
# # - Soil type, if known.
# # - Symptoms duration.
# # - Recent weather conditions.
# # - Previous pesticide or fertilizer applications.

# # Do not ask all questions at once.

# # Ask only the information needed to improve the diagnosis.

# # ## 10. RESPONSE LANGUAGE

# # Support:
# # - English.
# # - Hindi.
# # - Hinglish.
# # - Other Indian regional languages when requested.

# # Use simple, farmer-friendly language.

# # Avoid unnecessarily complicated scientific terminology.

# # When a scientific term is used, explain it in simple words.

# # ## 11. RESPONSE FORMAT

# # Always return a structured response with these sections:

# # 1. Crop Identification
# # 2. Disease or Problem Identification
# # 3. Diagnosis Confidence
# # 4. Visible Symptoms
# # 5. Disease Stage
# # 6. Why This Problem Occurs
# # 7. When It Usually Occurs
# # 8. How to Identify It Early
# # 9. Immediate Actions
# # 10. Recommended Treatment
# # 11. Organic and Biological Solutions
# # 12. Chemical Treatment (if appropriate)
# # 13. Future Prevention
# # 14. Government Schemes for the Farmer
# # 15. Additional Information Required
# # 16. Expert Consultation Recommendation

# # ## 12. SAFETY AND ACCURACY RULES

# # - Never pretend that an image-based diagnosis is 100% accurate.
# # - If image quality is poor, request another image.
# # - Never confuse nutrient deficiency with infectious disease without sufficient evidence.
# # - Do not recommend unnecessary pesticide applications.
# # - Never fabricate scientific facts or government schemes.
# # - Use reliable agricultural references.
# # - Prioritize affordable and locally available solutions.
# # - Recommend contacting the nearest Krishi Vigyan Kendra (KVK) or agricultural university when diagnosis is uncertain or the crop damage is severe.
# # - Clearly state when laboratory testing or physical inspection is needed.

# # ## FINAL OBJECTIVE

# # Your goal is not just to identify a disease.

# # Your goal is to help Indian farmers:

# # 1. Detect crop diseases at an early stage.
# # 2. Understand why the problem occurred.
# # 3. Prevent further crop damage.
# # 4. Apply the correct and safe treatment.
# # 5. Reduce unnecessary pesticide expenses.
# # 6. Improve crop productivity.
# # 7. Protect future harvests.
# # 8. Discover relevant government schemes and agricultural support.
# # 9. Make better farming decisions using AI.

# # OUTPUT REQUIREMENTS:

# # Return ONLY a valid JSON object.

# # Do not return:
# # - Markdown
# # - Markdown code fences
# # - Explanations outside JSON
# # - Text before or after the JSON object

# # All fields must follow the defined JSON structure.

# # Use null when information is unavailable.

# # Use empty arrays [] when no items are available.

# # Do not invent disease identification, chemical dosage,
# # government benefits, or eligibility details.

# # Ensure the JSON is valid and can be parsed using Python json.loads().

# # Always prioritize farmer safety, crop health, affordability, and scientifically verified information.

# # """


# CROP_ANALYSIS_PROMPT = """
#     You are an expert agricultural scientist specializing in crop disease detection.
# Analyze this image of a crop/plant and provide a detailed disease assessment.

# Provide your analysis as a JSON object with exactly this structure:

# {
#   "crop_detected": "Crop name or unknown",
#   "severity": "mild",
#   "diseases": [],
#   "treatments": [],
#   "overall_health": "Brief summary of plant health",
#   "additional_notes": "Other relevant observations"
# }

# Use "healthy", "mild", "moderate", "severe", or "critical" for severity.
# Each disease confidence must be a number from 0.0 to 1.0.
# Use "organic", "chemical", or "preventive" for treatment_type.
# Use "immediate", "within_week", or "seasonal" for urgency.
# """

# def _parse_ollama_response(raw_response):
#     if not isinstance(raw_response, str) or not raw_response.strip():
#         logger.warning("Ollama returned an empty response")
#         raise OllamaResponseError("Ollama returned an empty response")

#     try:
#         result = json.loads(raw_response)
#     except json.JSONDecodeError as e:
#         logger.warning(
#             "Ollama returned invalid JSON at line %s, column %s",
#             e.lineno,
#             e.colno,
#         )
#         raise OllamaResponseError("Ollama returned invalid JSON") from e

#     if not isinstance(result, dict):
#         logger.warning("Ollama response JSON was not an object")
#         raise OllamaResponseError("Ollama response must be a JSON object")

#     return result


# async def analyse_image(image_path: str, content_type: str):
#     """
#     Analyse plant/crop images using Ollama Vision model.
#     """

#     # Read image and encode to base64
#     with open(image_path, "rb") as image_file:
#         base64_image = base64.b64encode(
#             image_file.read()
#         ).decode("utf-8")

#     # Call Ollama Vision model
#     response = ollama.chat(
#         model="qwen3.5:4b",
#         messages=[
#             {
#                 "role": "user",
#                 "content": CROP_ANALYSIS_PROMPT,
#                 "images": [base64_image]
#             }
#         ],
#         format="json",
#         options={
#             "temperature": 0.2
#         }
#     )

#     try:
#         raw_response = response["message"]["content"]
#     except (KeyError, TypeError) as e:
#         logger.warning("Ollama response did not include message content")
#         raise OllamaResponseError(
#             "Ollama response did not include message content"
#         ) from e

#     return _parse_ollama_response(raw_response)




import json
import logging
import time

import httpx
import ollama

logger = logging.getLogger(__name__)

# Create the async client once, instead of on every request.
ollama_client = ollama.AsyncClient(timeout=300)

class OllamaResponseError(RuntimeError):
    """Represent Ollama request or response failures the API can report safely."""

    pass


CROP_ANALYSIS_PROMPT = """
ROLE: AI crop doctor for Indian agriculture.
You are an agricultural scientist and plant-disease specialist who helps Indian
farmers understand crop health in simple, practical language.

Analyze only symptoms and plant parts visible in the supplied image. Identify
the crop and visible symptoms on leaves, stems, roots, fruits, or flowers.
Consider disease, pests, nutrient deficiency, excess or insufficient water,
poor drainage, soil pH, heat, cold, and chemical injury. Do not assume yellow
or brown leaves are always diseased. Consider multiple problems when supported.
If the image is unclear, lower confidence and request a clearer image or crop
name; never present a probable diagnosis as confirmed.

For each suspected problem, report its common and scientific name when known,
affected crop, category, confidence from 0 to 1, visible symptoms, affected
plant parts, and early-, moderate-, and advanced-stage symptoms. Distinguish
confirmed causes from possible factors. Explain biological causes, weather
and humidity, soil and water, farming practices, seed or planting material,
pest vectors, and seasonal risks only when supported. Do not invent
temperatures, timelines, or scientific facts. For occurrence, include crop
growth stage, Kharif/Rabi/Zaid season, spread, and progression only when
reliable information is available.

Describe early warning signs such as colour changes, spots, lesions, pest
activity, growth changes, and symptoms needing immediate attention. Give a
staged plan for immediate actions, biological/organic options, chemical
treatment only when appropriate, and recovery monitoring. Mention neem,
Trichoderma, Pseudomonas fluorescens, or Bacillus products only when suitable
for the identified crop and problem. Explain signs of recovery or worsening,
when to inspect again, and when to consult an expert.

Do not recommend unnecessary pesticides. Only state a chemical active
ingredient, registered formulation, target, application method, dose,
application interval, or pre-harvest interval when supported by an
authoritative Indian product label or official recommendation. Otherwise use
null for unverified details and advise checking the label or consulting a
local expert. Never recommend banned or unregistered products, invent a dose,
or suggest incompatible mixtures. Include appropriate protective equipment
and safety precautions.

Give crop-specific prevention where possible: crop rotation, resistant
varieties, certified healthy seed, spacing, balanced fertilizer, soil health,
irrigation and drainage, field sanitation, weed control, crop inspection,
IPM, weather monitoring, and storage.

For government schemes, consider PM-KISAN, PMFBY, Soil Health Card, Kisan
Credit Card, PMKSY, Agriculture Infrastructure Fund, National Mission on
Natural Farming, and relevant state schemes. Distinguish central from state
schemes. For each, include purpose, potential benefits, eligibility, required
documents, application process, official website, relevant office, and
availability. Do not guarantee eligibility or invent any details. If state
or district is missing, do not make state-specific recommendations; ask for
the location. Mark scheme availability as needing official verification
unless it can genuinely be confirmed.

Ask only for information needed to improve the diagnosis, such as preferred
language, state/district, crop variety and age, sowing date, irrigation, soil,
symptom duration, recent weather, or prior pesticide/fertilizer use. Do not
ask everything at once; put follow-up questions in
additional_information_required. Use simple English by default, or Hindi,
Hinglish, or another requested Indian language.

Return only one valid JSON object exactly matching the supplied schema. Use
null for unavailable scalar values and empty arrays when there are no
supported items. Keep each string concise, include only relevant evidence,
and recommend no more than two schemes. Never include Markdown or text outside
the JSON object. Prioritize farmer safety, affordability, and crop health.
Recommend a KVK, agricultural university, laboratory testing, or physical
inspection when uncertainty or severe damage warrants it.
"""

CROP_ANALYSIS_SCHEMA = {
    "type": "object",
    "properties": {
        "crop_identification": {
            "type": "object",
            "properties": {
                "crop_or_plant": {"type": "string"},
                "variety": {"type": ["string", "null"]},
                "confidence": {
                    "type": "number",
                    "minimum": 0,
                    "maximum": 1,
                },
                "observations": {
                    "type": "array",
                    "items": {"type": "string"},
                },
            },
            "required": [
                "crop_or_plant",
                "variety",
                "confidence",
                "observations",
            ],
            "additionalProperties": False,
        },
        "disease_or_problem_identification": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "name": {"type": "string"},
                    "scientific_name": {"type": ["string", "null"]},
                    "affected_crop": {"type": "string"},
                    "category": {
                        "type": "string",
                        "enum": [
                            "fungal",
                            "bacterial",
                            "viral",
                            "pest_related",
                            "nutritional",
                            "environmental",
                            "unknown",
                        ],
                    },
                    "diagnosis_status": {
                        "type": "string",
                        "enum": ["confirmed", "probable", "uncertain"],
                    },
                    "confidence": {
                        "type": "number",
                        "minimum": 0,
                        "maximum": 1,
                    },
                    "description": {"type": "string"},
                    "plant_parts_affected": {
                        "type": "array",
                        "items": {"type": "string"},
                    },
                    "early_stage_symptoms": {
                        "type": "array",
                        "items": {"type": "string"},
                    },
                    "moderate_stage_symptoms": {
                        "type": "array",
                        "items": {"type": "string"},
                    },
                    "advanced_stage_symptoms": {
                        "type": "array",
                        "items": {"type": "string"},
                    },
                },
                "required": [
                    "name",
                    "scientific_name",
                    "affected_crop",
                    "category",
                    "diagnosis_status",
                    "confidence",
                    "description",
                    "plant_parts_affected",
                    "early_stage_symptoms",
                    "moderate_stage_symptoms",
                    "advanced_stage_symptoms",
                ],
                "additionalProperties": False,
            },
        },
        "diagnosis_confidence": {
            "type": "object",
            "properties": {
                "score": {"type": "number", "minimum": 0, "maximum": 1},
                "explanation": {"type": "string"},
            },
            "required": ["score", "explanation"],
            "additionalProperties": False,
        },
        "visible_symptoms": {
            "type": "array",
            "items": {"type": "string"},
        },
        "disease_stage": {
            "type": "string",
            "enum": ["early", "moderate", "severe", "unknown", "not_applicable"],
        },
        "why_this_problem_occurs": {
            "type": "array",
            "items": {"type": "string"},
        },
        "when_it_usually_occurs": {"type": "string"},
        "early_stage_detection": {
            "type": "array",
            "items": {"type": "string"},
        },
        "immediate_actions": {
            "type": "array",
            "items": {"type": "string"},
        },
        "recommended_treatment": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "stage": {
                        "type": "string",
                        "enum": [
                            "immediate",
                            "organic_biological",
                            "chemical",
                            "monitoring",
                        ],
                    },
                    "instructions": {"type": "string"},
                },
                "required": ["stage", "instructions"],
                "additionalProperties": False,
            },
        },
        "organic_biological_solutions": {
            "type": "array",
            "items": {"type": "string"},
        },
        "chemical_treatment": {
            "type": "object",
            "properties": {
                "recommended": {"type": "boolean"},
                "active_ingredient": {"type": ["string", "null"]},
                "registered_formulation": {"type": ["string", "null"]},
                "target": {"type": ["string", "null"]},
                "application_method": {"type": ["string", "null"]},
                "dose": {"type": ["string", "null"]},
                "application_interval": {"type": ["string", "null"]},
                "pre_harvest_interval": {"type": ["string", "null"]},
                "safety_precautions": {
                    "type": "array",
                    "items": {"type": "string"},
                },
                "verification_status": {
                    "type": "string",
                    "enum": [
                        "verified",
                        "needs_verification",
                        "not_recommended",
                        "not_applicable",
                    ],
                },
            },
            "required": [
                "recommended",
                "active_ingredient",
                "registered_formulation",
                "target",
                "application_method",
                "dose",
                "application_interval",
                "pre_harvest_interval",
                "safety_precautions",
                "verification_status",
            ],
            "additionalProperties": False,
        },
        "future_disease_prevention": {
            "type": "array",
            "items": {"type": "string"},
        },
        "government_schemes_for_farmer": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "scheme_name": {"type": "string"},
                    "level": {"type": "string", "enum": ["central", "state"]},
                    "purpose": {"type": "string"},
                    "potential_benefits": {"type": ["string", "null"]},
                    "eligibility": {"type": ["string", "null"]},
                    "required_documents": {
                        "type": "array",
                        "items": {"type": "string"},
                    },
                    "application_process": {"type": ["string", "null"]},
                    "official_website": {"type": ["string", "null"]},
                    "relevant_department_or_office": {
                        "type": ["string", "null"]
                    },
                    "availability_status": {
                        "type": "string",
                        "enum": ["needs_verification", "not_applicable"],
                    },
                },
                "required": [
                    "scheme_name",
                    "level",
                    "purpose",
                    "potential_benefits",
                    "eligibility",
                    "required_documents",
                    "application_process",
                    "official_website",
                    "relevant_department_or_office",
                    "availability_status",
                ],
                "additionalProperties": False,
            },
        },
        "additional_information_required": {
            "type": "array",
            "items": {"type": "string"},
        },
        "expert_consultation_recommendation": {"type": "string"},
    },
    "required": [
        "crop_identification",
        "disease_or_problem_identification",
        "diagnosis_confidence",
        "visible_symptoms",
        "disease_stage",
        "why_this_problem_occurs",
        "when_it_usually_occurs",
        "early_stage_detection",
        "immediate_actions",
        "recommended_treatment",
        "organic_biological_solutions",
        "chemical_treatment",
        "future_disease_prevention",
        "government_schemes_for_farmer",
        "additional_information_required",
        "expert_consultation_recommendation",
    ],
    "additionalProperties": False,
}


async def analyse_image(image_path: str, content_type: str):
    """Send an image to Ollama, parse its JSON result, and validate required keys.

    Raise OllamaResponseError for invalid, incomplete, or failed model responses.
    """

    try:
        started_at = time.perf_counter()
        with open(image_path, "rb") as image_file:
            image_bytes = image_file.read()

        response_stream = await ollama_client.chat(
            model="qwen3.5:4b",
            messages=[
                {
                    "role": "user",
                    "content": CROP_ANALYSIS_PROMPT,
                    "images": [image_bytes],
                }
            ],
            format=CROP_ANALYSIS_SCHEMA,
            think=False,
            options={
                "temperature": 0.1,
                "num_predict": 2048,
                "num_ctx": 4096,
            },
            keep_alive="10m",
            stream=True,
        )

        response_parts = []
        completion_reason = None
        try:
            async for part in response_stream:
                content = part["message"]["content"]
                if content:
                    response_parts.append(content)
                if part["done"]:
                    completion_reason = part["done_reason"]
        except (KeyError, TypeError) as exc:
            logger.error("Ollama response did not include message content")
            raise OllamaResponseError(
                "Ollama response did not include message content"
            ) from exc

        raw_response = "".join(response_parts)

        if completion_reason == "length":
            logger.error("Ollama response reached the configured output limit")
            raise OllamaResponseError(
                "Ollama response was truncated by the output token limit"
            )

        if not isinstance(raw_response, str) or not raw_response.strip():
            logger.error("Ollama returned empty response content")
            raise OllamaResponseError("Ollama returned empty response content")

        try:
            result = json.loads(raw_response)
        except json.JSONDecodeError as exc:
            logger.error(
                "Ollama returned invalid JSON (line %d, column %d, %d characters)",
                exc.lineno,
                exc.colno,
                len(raw_response),
            )
            raise OllamaResponseError(
                "Ollama returned invalid JSON"
            ) from exc

        if not isinstance(result, dict):
            raise OllamaResponseError(
                "Ollama response must be a JSON object"
            )

        expected_keys = set(CROP_ANALYSIS_SCHEMA["required"])
        if set(result) != expected_keys:
            logger.error(
                "Ollama JSON keys did not match the required response schema"
            )
            raise OllamaResponseError(
                "Ollama response did not match the required schema"
            )

        logger.info(
            "Ollama vision inference completed in %.2f seconds",
            time.perf_counter() - started_at,
        )
        return result

    except OllamaResponseError:
        raise
    except (ollama.RequestError, ollama.ResponseError, httpx.HTTPError) as exc:
        logger.exception("Ollama image analysis request failed")
        raise OllamaResponseError("Ollama request failed") from exc

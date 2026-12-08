"""مولّد تلقائياً — مكتبة nomic لـ APL.

مكتبة nomic للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية nomic، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NOMIC_FUNCS = {
    "نوميك_اتلاس_طبّق_بيانات": "nomic.atlas.map_data",
    "نوميك_اتلاس_طبّق_نص": "nomic.atlas.map_text",
    "نوميك_اتلاس_طبّق_يمبيدينجس": "nomic.atlas.map_embeddings",
    "نوميك_بيانات_وبيراتيونس_اتلاس_طبّق_بيانات": "nomic.data_operations.AtlasMapData",
    "نوميك_بيانات_وبيراتيونس_اتلاس_طبّق_تاجس": "nomic.data_operations.AtlasMapTags",
    "نوميك_بيانات_وبيراتيونس_اتلاس_طبّق_تاجس_أضف": "nomic.data_operations.AtlasMapTags.add",
    "نوميك_بيانات_وبيراتيونس_اتلاس_طبّق_تاجس_احذف": "nomic.data_operations.AtlasMapTags.remove",
    "نوميك_بيانات_وبيراتيونس_اتلاس_طبّق_تاجس_جلب_تاجس": "nomic.data_operations.AtlasMapTags.get_tags",
    "نوميك_بيانات_وبيراتيونس_اتلاس_طبّق_تاجس_جلب_داتومس_ين_تاج": "nomic.data_operations.AtlasMapTags.get_datums_in_tag",
    "نوميك_بيانات_وبيراتيونس_اتلاس_طبّق_توبيكس": "nomic.data_operations.AtlasMapTopics",
    "نوميك_بيانات_وبيراتيونس_اتلاس_طبّق_توبيكس_جلب_توبيك_دينسيتي": "nomic.data_operations.AtlasMapTopics.get_topic_density",
    "نوميك_بيانات_وبيراتيونس_اتلاس_طبّق_توبيكس_جمّع_حسب_توبيك": "nomic.data_operations.AtlasMapTopics.group_by_topic",
    "نوميك_بيانات_وبيراتيونس_اتلاس_طبّق_توبيكس_فيكتور_سيرتش_توبيكس": "nomic.data_operations.AtlasMapTopics.vector_search_topics",
    "نوميك_بيانات_وبيراتيونس_اتلاس_طبّق_دوبليكاتيس": "nomic.data_operations.AtlasMapDuplicates",
    "نوميك_بيانات_وبيراتيونس_اتلاس_طبّق_دوبليكاتيس_ديليتيون_كانديداتيس": "nomic.data_operations.AtlasMapDuplicates.deletion_candidates",
    "نوميك_بيانات_وبيراتيونس_اتلاس_طبّق_يمبيدينجس": "nomic.data_operations.AtlasMapEmbeddings",
    "نوميك_بيانات_وبيراتيونس_اتلاس_طبّق_يمبيدينجس_فيكتور_سيرتش": "nomic.data_operations.AtlasMapEmbeddings.vector_search",
    "نوميك_بيانات_ينفيرينك_بروجيكتيون_خيارات": "nomic.data_inference.ProjectionOptions",
    "نوميك_بيانات_ينفيرينك_فروم_قائمة": "nomic.data_inference.from_list",
    "نوميك_بيانات_ينفيرينك_كونفيرت_بيارو_ستشيما_فور_اتلاس": "nomic.data_inference.convert_pyarrow_schema_for_atlas",
    "نوميك_بيانات_ينفيرينك_نوميك_توبيك_خيارات": "nomic.data_inference.NomicTopicOptions",
    "نوميك_بيانات_ينفيرينك_نوميك_دوبليكاتيس_خيارات": "nomic.data_inference.NomicDuplicatesOptions",
    "نوميك_بيانات_ينفيرينك_نوميك_يمبيد_خيارات": "nomic.data_inference.NomicEmbedOptions",
    "نوميك_داتاسيت_اتلاس_بروجيكتيون": "nomic.dataset.AtlasProjection",
    "نوميك_داتاسيت_اتلاس_بيانات_تدفق": "nomic.dataset.AtlasDataStream",
    "نوميك_داتاسيت_اتلاس_بيانات_تدفق_جلب_كريدينتيالس": "nomic.dataset.AtlasDataStream.get_credentials",
    "نوميك_داتاسيت_اتلاس_داتاسيت": "nomic.dataset.AtlasDataset",
    "نوميك_داتاسيت_اتلاس_داتاسيت_أضف_بيانات": "nomic.dataset.AtlasDataset.add_data",
    "نوميك_داتاسيت_اتلاس_داتاسيت_إنشاء_فهرس": "nomic.dataset.AtlasDataset.create_index",
    "نوميك_داتاسيت_اتلاس_داتاسيت_احذف": "nomic.dataset.AtlasDataset.delete",
    "نوميك_داتاسيت_اتلاس_داتاسيت_احذف_بيانات": "nomic.dataset.AtlasDataset.delete_data",
    "نوميك_داتاسيت_اتلاس_داتاسيت_انتظار_فور_داتاسيت_قفل": "nomic.dataset.AtlasDataset.wait_for_dataset_lock",
    "نوميك_داتاسيت_اتلاس_داتاسيت_جلب_بيانات": "nomic.dataset.AtlasDataset.get_data",
    "نوميك_داتاسيت_اتلاس_داتاسيت_جلب_طبّق": "nomic.dataset.AtlasDataset.get_map",
    "نوميك_داتاسيت_اتلاس_داتاسيت_حدّث_مابس": "nomic.dataset.AtlasDataset.update_maps",
    "نوميك_داتاسيت_اتلاس_داتاسيت_حدّث_ينديسيس": "nomic.dataset.AtlasDataset.update_indices",
    "نوميك_داتاسيت_اتلاس_فهرس": "nomic.dataset.AtlasIndex",
    "نوميك_داتاسيت_اتلاس_كلاس": "nomic.dataset.AtlasClass",
    "نوميك_داتاسيت_اتلاس_كلاس_هل_فاليد_داتاسيت_يدينتيفير": "nomic.dataset.AtlasClass.is_valid_dataset_identifier",
    "نوميك_داتاسيت_اتلاس_وسير": "nomic.dataset.AtlasUser",
    "نوميك_داتاسيت_سوبورتس_اقرأ": "nomic.dataset.SupportsRead",
    "نوميك_داتاسيت_سوبورتس_اقرأ_اقرأ": "nomic.dataset.SupportsRead.read",
    "نوميك_كلي_جلب_ابي_كريدينتيالس": "nomic.cli.get_api_credentials",
    "نوميك_كلي_ريفريش_بيرير_توكين": "nomic.cli.refresh_bearer_token",
    "نوميك_كلي_سويتش": "nomic.cli.switch",
    "نوميك_كلي_فاليدات_ابي_هتب_ريسبونس": "nomic.cli.validate_api_http_response",
    "نوميك_كلي_لوجين": "nomic.cli.login",
    "نوميك_كلينت_بلاتفورم_تاسك": "nomic.client.PlatformTask",
    "نوميك_كلينت_بلاتفورم_تاسك_جلب": "nomic.client.PlatformTask.get",
    "نوميك_كلينت_تاسك_بيندينج": "nomic.client.TaskPending",
    "نوميك_كلينت_تاسك_فيليد": "nomic.client.TaskFailed",
    "نوميك_كلينت_جلب_كلينت": "nomic.client.get_client",
    "نوميك_كلينت_ريس_فور_ستاتوس_ويث_بودي": "nomic.client.raise_for_status_with_body",
    "نوميك_كلينت_سينتينيل": "nomic.client.Sentinel",
    "نوميك_كلينت_فورمات_بودي": "nomic.client.format_body",
    "نوميك_كلينت_موديلس_بارس_خيارات": "nomic.client_models.ParseOptions",
    "نوميك_كلينت_موديلس_بارس_ريكويست": "nomic.client_models.ParseRequest",
    "نوميك_كلينت_موديلس_تابل_سوماري_خيارات": "nomic.client_models.TableSummaryOptions",
    "نوميك_كلينت_موديلس_فيجور_سوماري_خيارات": "nomic.client_models.FigureSummaryOptions",
    "نوميك_كلينت_موديلس_كونتينت_يكستراكتيون_نمط": "nomic.client_models.ContentExtractionMode",
    "نوميك_كلينت_موديلس_وكر_لانجواج": "nomic.client_models.OcrLanguage",
    "نوميك_كلينت_موديلس_يكستراكت_خيارات": "nomic.client_models.ExtractOptions",
    "نوميك_كلينت_موديلس_يكستراكت_ريكويست": "nomic.client_models.ExtractRequest",
    "نوميك_كلينت_نوميك_كلينت": "nomic.client.NomicClient",
    "نوميك_كلينت_نوميك_كلينت_بارس": "nomic.client.NomicClient.parse",
    "نوميك_كلينت_نوميك_كلينت_وبلود_ملف": "nomic.client.NomicClient.upload_file",
    "نوميك_كلينت_نوميك_كلينت_يكستراكت": "nomic.client.NomicClient.extract",
    "نوميك_كلينت_وبلوديد_ملف": "nomic.client.UploadedFile",
    "نوميك_وتيلس_ارو_مكرر": "nomic.utils.arrow_iterator",
    "نوميك_وتيلس_اسيرت_فاليد_بروجيكت_يد": "nomic.utils.assert_valid_project_id",
    "نوميك_وتيلس_ب_64_صحيح": "nomic.utils.b64int",
    "نوميك_وتيلس_جلب_عشوائي_اسم": "nomic.utils.get_random_name",
    "نوميك_وتيلس_جلب_وبجيكت_حجم_ين_بايتات": "nomic.utils.get_object_size_in_bytes",
    "نوميك_وتيلس_دونلود_فيثير": "nomic.utils.download_feather",
    "نوميك_يمبيد_ريسيز_بيل": "nomic.embed.resize_pil",
    "نوميك_يمبيد_ريكويست_باكوف": "nomic.embed.request_backoff",
    "نوميك_يمبيد_فري_يمبيدينج_موديل": "nomic.embed.free_embedding_model",
    "نوميك_يمبيد_نص": "nomic.embed.text",
    "نوميك_يمبيد_نص_ابي_ريكويست": "nomic.embed.text_api_request",
    "نوميك_يمبيد_هل_باكوف_ستاتوس_كود": "nomic.embed.is_backoff_status_code",
    "نوميك_يمبيد_يماج": "nomic.embed.image",
    "نوميك_يمبيد_يماج_ابي_ريكويست": "nomic.embed.image_api_request",
}

NOMIC_CONSTS = {
    "نوميك_اتلاس_ATLAS_افتراضي_ID_FIELD": "nomic.atlas.ATLAS_DEFAULT_ID_FIELD",
    "نوميك_اتلاس_IMAGE_يمبيدينج_BATCH_SIZE": "nomic.atlas.IMAGE_EMBEDDING_BATCH_SIZE",
    "نوميك_اتلاس_MAX_ميموري_CHUNK": "nomic.atlas.MAX_MEMORY_CHUNK",
    "نوميك_اتلاس_افتراضي_INDEX_N_نيغبورس": "nomic.atlas.DEFAULT_INDEX_N_NEIGHBORS",
    "نوميك_اتلاس_افتراضي_LARGE_بروجيكتيون_N_نيغبورس": "nomic.atlas.DEFAULT_LARGE_PROJECTION_N_NEIGHBORS",
    "نوميك_اتلاس_افتراضي_LARGE_بروجيكتيون_يبوتشس": "nomic.atlas.DEFAULT_LARGE_PROJECTION_EPOCHS",
    "نوميك_اتلاس_افتراضي_بروجيكتيون_N_نيغبورس": "nomic.atlas.DEFAULT_PROJECTION_N_NEIGHBORS",
    "نوميك_اتلاس_افتراضي_بروجيكتيون_RHO": "nomic.atlas.DEFAULT_PROJECTION_RHO",
    "نوميك_اتلاس_افتراضي_بروجيكتيون_سبريد": "nomic.atlas.DEFAULT_PROJECTION_SPREAD",
    "نوميك_اتلاس_افتراضي_بروجيكتيون_يبوتشس": "nomic.atlas.DEFAULT_PROJECTION_EPOCHS",
    "نوميك_اتلاس_افتراضي_دوبليكات_ثريشولد": "nomic.atlas.DEFAULT_DUPLICATE_THRESHOLD",
    "نوميك_اتلاس_يمبيدينج_باجيناتيون_LIMIT": "nomic.atlas.EMBEDDING_PAGINATION_LIMIT",
    "نوميك_بيانات_ينفيرينك_افتراضي_دوبليكات_ثريشولد": "nomic.data_inference.DEFAULT_DUPLICATE_THRESHOLD",
    "نوميك_داتاسيت_ATLAS_افتراضي_ID_FIELD": "nomic.dataset.ATLAS_DEFAULT_ID_FIELD",
    "نوميك_داتاسيت_IMAGE_يمبيدينج_BATCH_SIZE": "nomic.dataset.IMAGE_EMBEDDING_BATCH_SIZE",
    "نوميك_داتاسيت_MAX_ميموري_CHUNK": "nomic.dataset.MAX_MEMORY_CHUNK",
    "نوميك_داتاسيت_TYPE_تشيكينج": "nomic.dataset.TYPE_CHECKING",
    "نوميك_داتاسيت_افتراضي_INDEX_N_نيغبورس": "nomic.dataset.DEFAULT_INDEX_N_NEIGHBORS",
    "نوميك_داتاسيت_افتراضي_LARGE_بروجيكتيون_N_نيغبورس": "nomic.dataset.DEFAULT_LARGE_PROJECTION_N_NEIGHBORS",
    "نوميك_داتاسيت_افتراضي_LARGE_بروجيكتيون_يبوتشس": "nomic.dataset.DEFAULT_LARGE_PROJECTION_EPOCHS",
    "نوميك_داتاسيت_افتراضي_بروجيكتيون_N_نيغبورس": "nomic.dataset.DEFAULT_PROJECTION_N_NEIGHBORS",
    "نوميك_داتاسيت_افتراضي_بروجيكتيون_RHO": "nomic.dataset.DEFAULT_PROJECTION_RHO",
    "نوميك_داتاسيت_افتراضي_بروجيكتيون_سبريد": "nomic.dataset.DEFAULT_PROJECTION_SPREAD",
    "نوميك_داتاسيت_افتراضي_بروجيكتيون_يبوتشس": "nomic.dataset.DEFAULT_PROJECTION_EPOCHS",
    "نوميك_داتاسيت_افتراضي_دوبليكات_ثريشولد": "nomic.dataset.DEFAULT_DUPLICATE_THRESHOLD",
    "نوميك_داتاسيت_يمبيدينج_باجيناتيون_LIMIT": "nomic.dataset.EMBEDDING_PAGINATION_LIMIT",
    "نوميك_سيتينجس_ATLAS_افتراضي_ID_FIELD": "nomic.settings.ATLAS_DEFAULT_ID_FIELD",
    "نوميك_سيتينجس_IMAGE_يمبيدينج_BATCH_SIZE": "nomic.settings.IMAGE_EMBEDDING_BATCH_SIZE",
    "نوميك_سيتينجس_MAX_ميموري_CHUNK": "nomic.settings.MAX_MEMORY_CHUNK",
    "نوميك_سيتينجس_افتراضي_INDEX_N_نيغبورس": "nomic.settings.DEFAULT_INDEX_N_NEIGHBORS",
    "نوميك_سيتينجس_افتراضي_LARGE_بروجيكتيون_N_نيغبورس": "nomic.settings.DEFAULT_LARGE_PROJECTION_N_NEIGHBORS",
    "نوميك_سيتينجس_افتراضي_LARGE_بروجيكتيون_يبوتشس": "nomic.settings.DEFAULT_LARGE_PROJECTION_EPOCHS",
    "نوميك_سيتينجس_افتراضي_بروجيكتيون_N_نيغبورس": "nomic.settings.DEFAULT_PROJECTION_N_NEIGHBORS",
    "نوميك_سيتينجس_افتراضي_بروجيكتيون_RHO": "nomic.settings.DEFAULT_PROJECTION_RHO",
    "نوميك_سيتينجس_افتراضي_بروجيكتيون_سبريد": "nomic.settings.DEFAULT_PROJECTION_SPREAD",
    "نوميك_سيتينجس_افتراضي_بروجيكتيون_يبوتشس": "nomic.settings.DEFAULT_PROJECTION_EPOCHS",
    "نوميك_سيتينجس_افتراضي_دوبليكات_ثريشولد": "nomic.settings.DEFAULT_DUPLICATE_THRESHOLD",
    "نوميك_سيتينجس_يمبيدينج_باجيناتيون_LIMIT": "nomic.settings.EMBEDDING_PAGINATION_LIMIT",
    "نوميك_كلينت_MAX_فيلريسب_طول": "nomic.client.MAX_FAILRESP_LENGTH",
    "نوميك_يمبيد_ATLAS_افتراضي_ID_FIELD": "nomic.embed.ATLAS_DEFAULT_ID_FIELD",
    "نوميك_يمبيد_IMAGE_يمبيدينج_BATCH_SIZE": "nomic.embed.IMAGE_EMBEDDING_BATCH_SIZE",
    "نوميك_يمبيد_MAX_IMAGE_ريكويست_SIZE": "nomic.embed.MAX_IMAGE_REQUEST_SIZE",
    "نوميك_يمبيد_MAX_TEXT_ريكويست_SIZE": "nomic.embed.MAX_TEXT_REQUEST_SIZE",
    "نوميك_يمبيد_MAX_ميموري_CHUNK": "nomic.embed.MAX_MEMORY_CHUNK",
    "نوميك_يمبيد_MIN_يمبيدينج_ديمينسيوناليتي": "nomic.embed.MIN_EMBEDDING_DIMENSIONALITY",
    "نوميك_يمبيد_TYPE_تشيكينج": "nomic.embed.TYPE_CHECKING",
    "نوميك_يمبيد_افتراضي_INDEX_N_نيغبورس": "nomic.embed.DEFAULT_INDEX_N_NEIGHBORS",
    "نوميك_يمبيد_افتراضي_LARGE_بروجيكتيون_N_نيغبورس": "nomic.embed.DEFAULT_LARGE_PROJECTION_N_NEIGHBORS",
    "نوميك_يمبيد_افتراضي_LARGE_بروجيكتيون_يبوتشس": "nomic.embed.DEFAULT_LARGE_PROJECTION_EPOCHS",
    "نوميك_يمبيد_افتراضي_بروجيكتيون_N_نيغبورس": "nomic.embed.DEFAULT_PROJECTION_N_NEIGHBORS",
    "نوميك_يمبيد_افتراضي_بروجيكتيون_RHO": "nomic.embed.DEFAULT_PROJECTION_RHO",
    "نوميك_يمبيد_افتراضي_بروجيكتيون_سبريد": "nomic.embed.DEFAULT_PROJECTION_SPREAD",
    "نوميك_يمبيد_افتراضي_بروجيكتيون_يبوتشس": "nomic.embed.DEFAULT_PROJECTION_EPOCHS",
    "نوميك_يمبيد_افتراضي_دوبليكات_ثريشولد": "nomic.embed.DEFAULT_DUPLICATE_THRESHOLD",
    "نوميك_يمبيد_يمبيدينج_باجيناتيون_LIMIT": "nomic.embed.EMBEDDING_PAGINATION_LIMIT",
}

IMPORT_MODULES = ['nomic', 'nomic.atlas', 'nomic.cli', 'nomic.client', 'nomic.client_models', 'nomic.data_inference', 'nomic.data_operations', 'nomic.dataset', 'nomic.embed', 'nomic.settings', 'nomic.utils']
IMPORT_CHECK = r"(?<![\w.])(?:nomic)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NOMIC_HELP = [
    "# nomic - مكتبة nomic للغة APL",
]

_NOMIC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _nomic_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NOMIC_CONSTS:
        return NOMIC_CONSTS[word]
    if word in NOMIC_FUNCS:
        return NOMIC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NOMIC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NOMIC_TOKEN.sub(_nomic_replace, text)

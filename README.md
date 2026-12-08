# مكتبة nomic للغة APL

مكتبة nomic للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `nomic`.

## التثبيت

```
عمار مكتبة تحميل nomic
```

أو من داخل مشروعك:

```apl
استورد nomic
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `nomic`، فلازم تكون متسطبة:

```
pip install nomic
```

## الكلمات اللي بتضيفها

**137 عنصراً عربياً** (الدوال: 82، الثوابت: 55).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `نوميك_اتلاس_طبّق_بيانات` | `nomic.atlas.map_data` | دالة |
| `نوميك_اتلاس_طبّق_نص` | `nomic.atlas.map_text` | دالة |
| `نوميك_اتلاس_طبّق_يمبيدينجس` | `nomic.atlas.map_embeddings` | دالة |
| `نوميك_بيانات_وبيراتيونس_اتلاس_طبّق_بيانات` | `nomic.data_operations.AtlasMapData` | دالة |
| `نوميك_بيانات_وبيراتيونس_اتلاس_طبّق_تاجس` | `nomic.data_operations.AtlasMapTags` | دالة |
| `نوميك_بيانات_وبيراتيونس_اتلاس_طبّق_تاجس_أضف` | `nomic.data_operations.AtlasMapTags.add` | دالة |
| `نوميك_بيانات_وبيراتيونس_اتلاس_طبّق_تاجس_احذف` | `nomic.data_operations.AtlasMapTags.remove` | دالة |
| `نوميك_بيانات_وبيراتيونس_اتلاس_طبّق_تاجس_جلب_تاجس` | `nomic.data_operations.AtlasMapTags.get_tags` | دالة |
| `نوميك_بيانات_وبيراتيونس_اتلاس_طبّق_تاجس_جلب_داتومس_ين_تاج` | `nomic.data_operations.AtlasMapTags.get_datums_in_tag` | دالة |
| `نوميك_بيانات_وبيراتيونس_اتلاس_طبّق_توبيكس` | `nomic.data_operations.AtlasMapTopics` | دالة |
| `نوميك_بيانات_وبيراتيونس_اتلاس_طبّق_توبيكس_جلب_توبيك_دينسيتي` | `nomic.data_operations.AtlasMapTopics.get_topic_density` | دالة |
| `نوميك_بيانات_وبيراتيونس_اتلاس_طبّق_توبيكس_جمّع_حسب_توبيك` | `nomic.data_operations.AtlasMapTopics.group_by_topic` | دالة |
| `نوميك_بيانات_وبيراتيونس_اتلاس_طبّق_توبيكس_فيكتور_سيرتش_توبيكس` | `nomic.data_operations.AtlasMapTopics.vector_search_topics` | دالة |
| `نوميك_بيانات_وبيراتيونس_اتلاس_طبّق_دوبليكاتيس` | `nomic.data_operations.AtlasMapDuplicates` | دالة |
| `نوميك_بيانات_وبيراتيونس_اتلاس_طبّق_دوبليكاتيس_ديليتيون_كانديداتيس` | `nomic.data_operations.AtlasMapDuplicates.deletion_candidates` | دالة |
| `نوميك_بيانات_وبيراتيونس_اتلاس_طبّق_يمبيدينجس` | `nomic.data_operations.AtlasMapEmbeddings` | دالة |
| `نوميك_بيانات_وبيراتيونس_اتلاس_طبّق_يمبيدينجس_فيكتور_سيرتش` | `nomic.data_operations.AtlasMapEmbeddings.vector_search` | دالة |
| `نوميك_بيانات_ينفيرينك_بروجيكتيون_خيارات` | `nomic.data_inference.ProjectionOptions` | دالة |
| `نوميك_بيانات_ينفيرينك_فروم_قائمة` | `nomic.data_inference.from_list` | دالة |
| `نوميك_بيانات_ينفيرينك_كونفيرت_بيارو_ستشيما_فور_اتلاس` | `nomic.data_inference.convert_pyarrow_schema_for_atlas` | دالة |
| `نوميك_بيانات_ينفيرينك_نوميك_توبيك_خيارات` | `nomic.data_inference.NomicTopicOptions` | دالة |
| `نوميك_بيانات_ينفيرينك_نوميك_دوبليكاتيس_خيارات` | `nomic.data_inference.NomicDuplicatesOptions` | دالة |
| `نوميك_بيانات_ينفيرينك_نوميك_يمبيد_خيارات` | `nomic.data_inference.NomicEmbedOptions` | دالة |
| `نوميك_داتاسيت_اتلاس_بروجيكتيون` | `nomic.dataset.AtlasProjection` | دالة |
| `نوميك_داتاسيت_اتلاس_بيانات_تدفق` | `nomic.dataset.AtlasDataStream` | دالة |
| `نوميك_داتاسيت_اتلاس_بيانات_تدفق_جلب_كريدينتيالس` | `nomic.dataset.AtlasDataStream.get_credentials` | دالة |
| `نوميك_داتاسيت_اتلاس_داتاسيت` | `nomic.dataset.AtlasDataset` | دالة |
| `نوميك_داتاسيت_اتلاس_داتاسيت_أضف_بيانات` | `nomic.dataset.AtlasDataset.add_data` | دالة |
| `نوميك_داتاسيت_اتلاس_داتاسيت_إنشاء_فهرس` | `nomic.dataset.AtlasDataset.create_index` | دالة |
| `نوميك_داتاسيت_اتلاس_داتاسيت_احذف` | `nomic.dataset.AtlasDataset.delete` | دالة |
| `نوميك_داتاسيت_اتلاس_داتاسيت_احذف_بيانات` | `nomic.dataset.AtlasDataset.delete_data` | دالة |
| `نوميك_داتاسيت_اتلاس_داتاسيت_انتظار_فور_داتاسيت_قفل` | `nomic.dataset.AtlasDataset.wait_for_dataset_lock` | دالة |
| `نوميك_داتاسيت_اتلاس_داتاسيت_جلب_بيانات` | `nomic.dataset.AtlasDataset.get_data` | دالة |
| `نوميك_داتاسيت_اتلاس_داتاسيت_جلب_طبّق` | `nomic.dataset.AtlasDataset.get_map` | دالة |
| `نوميك_داتاسيت_اتلاس_داتاسيت_حدّث_مابس` | `nomic.dataset.AtlasDataset.update_maps` | دالة |
| `نوميك_داتاسيت_اتلاس_داتاسيت_حدّث_ينديسيس` | `nomic.dataset.AtlasDataset.update_indices` | دالة |
| `نوميك_داتاسيت_اتلاس_فهرس` | `nomic.dataset.AtlasIndex` | دالة |
| `نوميك_داتاسيت_اتلاس_كلاس` | `nomic.dataset.AtlasClass` | دالة |
| `نوميك_داتاسيت_اتلاس_كلاس_هل_فاليد_داتاسيت_يدينتيفير` | `nomic.dataset.AtlasClass.is_valid_dataset_identifier` | دالة |
| `نوميك_داتاسيت_اتلاس_وسير` | `nomic.dataset.AtlasUser` | دالة |
| `نوميك_داتاسيت_سوبورتس_اقرأ` | `nomic.dataset.SupportsRead` | دالة |
| `نوميك_داتاسيت_سوبورتس_اقرأ_اقرأ` | `nomic.dataset.SupportsRead.read` | دالة |
| `نوميك_كلي_جلب_ابي_كريدينتيالس` | `nomic.cli.get_api_credentials` | دالة |
| `نوميك_كلي_ريفريش_بيرير_توكين` | `nomic.cli.refresh_bearer_token` | دالة |
| `نوميك_كلي_سويتش` | `nomic.cli.switch` | دالة |
| `نوميك_كلي_فاليدات_ابي_هتب_ريسبونس` | `nomic.cli.validate_api_http_response` | دالة |
| `نوميك_كلي_لوجين` | `nomic.cli.login` | دالة |
| `نوميك_كلينت_بلاتفورم_تاسك` | `nomic.client.PlatformTask` | دالة |
| `نوميك_كلينت_بلاتفورم_تاسك_جلب` | `nomic.client.PlatformTask.get` | دالة |
| `نوميك_كلينت_تاسك_بيندينج` | `nomic.client.TaskPending` | دالة |
| `نوميك_كلينت_تاسك_فيليد` | `nomic.client.TaskFailed` | دالة |
| `نوميك_كلينت_جلب_كلينت` | `nomic.client.get_client` | دالة |
| `نوميك_كلينت_ريس_فور_ستاتوس_ويث_بودي` | `nomic.client.raise_for_status_with_body` | دالة |
| `نوميك_كلينت_سينتينيل` | `nomic.client.Sentinel` | دالة |
| `نوميك_كلينت_فورمات_بودي` | `nomic.client.format_body` | دالة |
| `نوميك_كلينت_موديلس_بارس_خيارات` | `nomic.client_models.ParseOptions` | دالة |
| `نوميك_كلينت_موديلس_بارس_ريكويست` | `nomic.client_models.ParseRequest` | دالة |
| `نوميك_كلينت_موديلس_تابل_سوماري_خيارات` | `nomic.client_models.TableSummaryOptions` | دالة |
| `نوميك_كلينت_موديلس_فيجور_سوماري_خيارات` | `nomic.client_models.FigureSummaryOptions` | دالة |
| `نوميك_كلينت_موديلس_كونتينت_يكستراكتيون_نمط` | `nomic.client_models.ContentExtractionMode` | دالة |
| `نوميك_كلينت_موديلس_وكر_لانجواج` | `nomic.client_models.OcrLanguage` | دالة |
| `نوميك_كلينت_موديلس_يكستراكت_خيارات` | `nomic.client_models.ExtractOptions` | دالة |
| `نوميك_كلينت_موديلس_يكستراكت_ريكويست` | `nomic.client_models.ExtractRequest` | دالة |
| `نوميك_كلينت_نوميك_كلينت` | `nomic.client.NomicClient` | دالة |
| `نوميك_كلينت_نوميك_كلينت_بارس` | `nomic.client.NomicClient.parse` | دالة |
| `نوميك_كلينت_نوميك_كلينت_وبلود_ملف` | `nomic.client.NomicClient.upload_file` | دالة |
| `نوميك_كلينت_نوميك_كلينت_يكستراكت` | `nomic.client.NomicClient.extract` | دالة |
| `نوميك_كلينت_وبلوديد_ملف` | `nomic.client.UploadedFile` | دالة |
| `نوميك_وتيلس_ارو_مكرر` | `nomic.utils.arrow_iterator` | دالة |
| `نوميك_وتيلس_اسيرت_فاليد_بروجيكت_يد` | `nomic.utils.assert_valid_project_id` | دالة |
| `نوميك_وتيلس_ب_64_صحيح` | `nomic.utils.b64int` | دالة |
| `نوميك_وتيلس_جلب_عشوائي_اسم` | `nomic.utils.get_random_name` | دالة |
| `نوميك_وتيلس_جلب_وبجيكت_حجم_ين_بايتات` | `nomic.utils.get_object_size_in_bytes` | دالة |
| `نوميك_وتيلس_دونلود_فيثير` | `nomic.utils.download_feather` | دالة |
| `نوميك_يمبيد_ريسيز_بيل` | `nomic.embed.resize_pil` | دالة |
| `نوميك_يمبيد_ريكويست_باكوف` | `nomic.embed.request_backoff` | دالة |
| `نوميك_يمبيد_فري_يمبيدينج_موديل` | `nomic.embed.free_embedding_model` | دالة |
| `نوميك_يمبيد_نص` | `nomic.embed.text` | دالة |
| `نوميك_يمبيد_نص_ابي_ريكويست` | `nomic.embed.text_api_request` | دالة |
| `نوميك_يمبيد_هل_باكوف_ستاتوس_كود` | `nomic.embed.is_backoff_status_code` | دالة |
| `نوميك_يمبيد_يماج` | `nomic.embed.image` | دالة |
| `نوميك_يمبيد_يماج_ابي_ريكويست` | `nomic.embed.image_api_request` | دالة |
| `نوميك_اتلاس_ATLAS_افتراضي_ID_FIELD` | `nomic.atlas.ATLAS_DEFAULT_ID_FIELD` | ثابت |
| `نوميك_اتلاس_IMAGE_يمبيدينج_BATCH_SIZE` | `nomic.atlas.IMAGE_EMBEDDING_BATCH_SIZE` | ثابت |
| `نوميك_اتلاس_MAX_ميموري_CHUNK` | `nomic.atlas.MAX_MEMORY_CHUNK` | ثابت |
| `نوميك_اتلاس_افتراضي_INDEX_N_نيغبورس` | `nomic.atlas.DEFAULT_INDEX_N_NEIGHBORS` | ثابت |
| `نوميك_اتلاس_افتراضي_LARGE_بروجيكتيون_N_نيغبورس` | `nomic.atlas.DEFAULT_LARGE_PROJECTION_N_NEIGHBORS` | ثابت |
| `نوميك_اتلاس_افتراضي_LARGE_بروجيكتيون_يبوتشس` | `nomic.atlas.DEFAULT_LARGE_PROJECTION_EPOCHS` | ثابت |
| `نوميك_اتلاس_افتراضي_بروجيكتيون_N_نيغبورس` | `nomic.atlas.DEFAULT_PROJECTION_N_NEIGHBORS` | ثابت |
| `نوميك_اتلاس_افتراضي_بروجيكتيون_RHO` | `nomic.atlas.DEFAULT_PROJECTION_RHO` | ثابت |
| `نوميك_اتلاس_افتراضي_بروجيكتيون_سبريد` | `nomic.atlas.DEFAULT_PROJECTION_SPREAD` | ثابت |
| `نوميك_اتلاس_افتراضي_بروجيكتيون_يبوتشس` | `nomic.atlas.DEFAULT_PROJECTION_EPOCHS` | ثابت |
| `نوميك_اتلاس_افتراضي_دوبليكات_ثريشولد` | `nomic.atlas.DEFAULT_DUPLICATE_THRESHOLD` | ثابت |
| `نوميك_اتلاس_يمبيدينج_باجيناتيون_LIMIT` | `nomic.atlas.EMBEDDING_PAGINATION_LIMIT` | ثابت |
| `نوميك_بيانات_ينفيرينك_افتراضي_دوبليكات_ثريشولد` | `nomic.data_inference.DEFAULT_DUPLICATE_THRESHOLD` | ثابت |
| `نوميك_داتاسيت_ATLAS_افتراضي_ID_FIELD` | `nomic.dataset.ATLAS_DEFAULT_ID_FIELD` | ثابت |
| `نوميك_داتاسيت_IMAGE_يمبيدينج_BATCH_SIZE` | `nomic.dataset.IMAGE_EMBEDDING_BATCH_SIZE` | ثابت |
| `نوميك_داتاسيت_MAX_ميموري_CHUNK` | `nomic.dataset.MAX_MEMORY_CHUNK` | ثابت |
| `نوميك_داتاسيت_TYPE_تشيكينج` | `nomic.dataset.TYPE_CHECKING` | ثابت |
| `نوميك_داتاسيت_افتراضي_INDEX_N_نيغبورس` | `nomic.dataset.DEFAULT_INDEX_N_NEIGHBORS` | ثابت |
| `نوميك_داتاسيت_افتراضي_LARGE_بروجيكتيون_N_نيغبورس` | `nomic.dataset.DEFAULT_LARGE_PROJECTION_N_NEIGHBORS` | ثابت |
| `نوميك_داتاسيت_افتراضي_LARGE_بروجيكتيون_يبوتشس` | `nomic.dataset.DEFAULT_LARGE_PROJECTION_EPOCHS` | ثابت |
| `نوميك_داتاسيت_افتراضي_بروجيكتيون_N_نيغبورس` | `nomic.dataset.DEFAULT_PROJECTION_N_NEIGHBORS` | ثابت |
| `نوميك_داتاسيت_افتراضي_بروجيكتيون_RHO` | `nomic.dataset.DEFAULT_PROJECTION_RHO` | ثابت |
| `نوميك_داتاسيت_افتراضي_بروجيكتيون_سبريد` | `nomic.dataset.DEFAULT_PROJECTION_SPREAD` | ثابت |
| `نوميك_داتاسيت_افتراضي_بروجيكتيون_يبوتشس` | `nomic.dataset.DEFAULT_PROJECTION_EPOCHS` | ثابت |
| `نوميك_داتاسيت_افتراضي_دوبليكات_ثريشولد` | `nomic.dataset.DEFAULT_DUPLICATE_THRESHOLD` | ثابت |
| `نوميك_داتاسيت_يمبيدينج_باجيناتيون_LIMIT` | `nomic.dataset.EMBEDDING_PAGINATION_LIMIT` | ثابت |
| `نوميك_سيتينجس_ATLAS_افتراضي_ID_FIELD` | `nomic.settings.ATLAS_DEFAULT_ID_FIELD` | ثابت |
| `نوميك_سيتينجس_IMAGE_يمبيدينج_BATCH_SIZE` | `nomic.settings.IMAGE_EMBEDDING_BATCH_SIZE` | ثابت |
| `نوميك_سيتينجس_MAX_ميموري_CHUNK` | `nomic.settings.MAX_MEMORY_CHUNK` | ثابت |
| `نوميك_سيتينجس_افتراضي_INDEX_N_نيغبورس` | `nomic.settings.DEFAULT_INDEX_N_NEIGHBORS` | ثابت |
| `نوميك_سيتينجس_افتراضي_LARGE_بروجيكتيون_N_نيغبورس` | `nomic.settings.DEFAULT_LARGE_PROJECTION_N_NEIGHBORS` | ثابت |
| `نوميك_سيتينجس_افتراضي_LARGE_بروجيكتيون_يبوتشس` | `nomic.settings.DEFAULT_LARGE_PROJECTION_EPOCHS` | ثابت |
| `نوميك_سيتينجس_افتراضي_بروجيكتيون_N_نيغبورس` | `nomic.settings.DEFAULT_PROJECTION_N_NEIGHBORS` | ثابت |
| `نوميك_سيتينجس_افتراضي_بروجيكتيون_RHO` | `nomic.settings.DEFAULT_PROJECTION_RHO` | ثابت |
| `نوميك_سيتينجس_افتراضي_بروجيكتيون_سبريد` | `nomic.settings.DEFAULT_PROJECTION_SPREAD` | ثابت |
| `نوميك_سيتينجس_افتراضي_بروجيكتيون_يبوتشس` | `nomic.settings.DEFAULT_PROJECTION_EPOCHS` | ثابت |
| `نوميك_سيتينجس_افتراضي_دوبليكات_ثريشولد` | `nomic.settings.DEFAULT_DUPLICATE_THRESHOLD` | ثابت |
| `نوميك_سيتينجس_يمبيدينج_باجيناتيون_LIMIT` | `nomic.settings.EMBEDDING_PAGINATION_LIMIT` | ثابت |
| `نوميك_كلينت_MAX_فيلريسب_طول` | `nomic.client.MAX_FAILRESP_LENGTH` | ثابت |
| `نوميك_يمبيد_ATLAS_افتراضي_ID_FIELD` | `nomic.embed.ATLAS_DEFAULT_ID_FIELD` | ثابت |
| `نوميك_يمبيد_IMAGE_يمبيدينج_BATCH_SIZE` | `nomic.embed.IMAGE_EMBEDDING_BATCH_SIZE` | ثابت |
| `نوميك_يمبيد_MAX_IMAGE_ريكويست_SIZE` | `nomic.embed.MAX_IMAGE_REQUEST_SIZE` | ثابت |
| `نوميك_يمبيد_MAX_TEXT_ريكويست_SIZE` | `nomic.embed.MAX_TEXT_REQUEST_SIZE` | ثابت |
| `نوميك_يمبيد_MAX_ميموري_CHUNK` | `nomic.embed.MAX_MEMORY_CHUNK` | ثابت |
| `نوميك_يمبيد_MIN_يمبيدينج_ديمينسيوناليتي` | `nomic.embed.MIN_EMBEDDING_DIMENSIONALITY` | ثابت |
| `نوميك_يمبيد_TYPE_تشيكينج` | `nomic.embed.TYPE_CHECKING` | ثابت |
| `نوميك_يمبيد_افتراضي_INDEX_N_نيغبورس` | `nomic.embed.DEFAULT_INDEX_N_NEIGHBORS` | ثابت |
| `نوميك_يمبيد_افتراضي_LARGE_بروجيكتيون_N_نيغبورس` | `nomic.embed.DEFAULT_LARGE_PROJECTION_N_NEIGHBORS` | ثابت |
| `نوميك_يمبيد_افتراضي_LARGE_بروجيكتيون_يبوتشس` | `nomic.embed.DEFAULT_LARGE_PROJECTION_EPOCHS` | ثابت |
| `نوميك_يمبيد_افتراضي_بروجيكتيون_N_نيغبورس` | `nomic.embed.DEFAULT_PROJECTION_N_NEIGHBORS` | ثابت |
| `نوميك_يمبيد_افتراضي_بروجيكتيون_RHO` | `nomic.embed.DEFAULT_PROJECTION_RHO` | ثابت |
| `نوميك_يمبيد_افتراضي_بروجيكتيون_سبريد` | `nomic.embed.DEFAULT_PROJECTION_SPREAD` | ثابت |
| `نوميك_يمبيد_افتراضي_بروجيكتيون_يبوتشس` | `nomic.embed.DEFAULT_PROJECTION_EPOCHS` | ثابت |
| `نوميك_يمبيد_افتراضي_دوبليكات_ثريشولد` | `nomic.embed.DEFAULT_DUPLICATE_THRESHOLD` | ثابت |
| `نوميك_يمبيد_يمبيدينج_باجيناتيون_LIMIT` | `nomic.embed.EMBEDDING_PAGINATION_LIMIT` | ثابت |

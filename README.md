# مكتبة webdavclient3 للغة APL

مكتبة webdav3 للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `webdav3`.

## التثبيت

```
عمار مكتبة تحميل webdavclient3
```

أو من داخل مشروعك:

```apl
استورد webdav3
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `webdav3`، فلازم تكون متسطبة:

```
pip install webdavclient3
```

## الكلمات اللي بتضيفها

**103 عنصراً عربياً** (الدوال: 103، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ويبداف_3_كلينت_جلب_خيارات` | `webdav3.client.get_options` | دالة |
| `ويبداف_3_كلينت_ريساورك` | `webdav3.client.Resource` | دالة |
| `ويبداف_3_كلينت_ريساورك_اقرأ` | `webdav3.client.Resource.read` | دالة |
| `ويبداف_3_كلينت_ريساورك_اقرأ_اسينك` | `webdav3.client.Resource.read_async` | دالة |
| `ويبداف_3_كلينت_ريساورك_اقرأ_فروم` | `webdav3.client.Resource.read_from` | دالة |
| `ويبداف_3_كلينت_ريساورك_اكتب` | `webdav3.client.Resource.write` | دالة |
| `ويبداف_3_كلينت_ريساورك_اكتب_إلى` | `webdav3.client.Resource.write_to` | دالة |
| `ويبداف_3_كلينت_ريساورك_اكتب_اسينك` | `webdav3.client.Resource.write_async` | دالة |
| `ويبداف_3_كلينت_ريساورك_انسخ` | `webdav3.client.Resource.copy` | دالة |
| `ويبداف_3_كلينت_ريساورك_بوبليش` | `webdav3.client.Resource.publish` | دالة |
| `ويبداف_3_كلينت_ريساورك_تشيك` | `webdav3.client.Resource.check` | دالة |
| `ويبداف_3_كلينت_ريساورك_جلب_بروبيرتي` | `webdav3.client.Resource.get_property` | دالة |
| `ويبداف_3_كلينت_ريساورك_رينام` | `webdav3.client.Resource.rename` | دالة |
| `ويبداف_3_كلينت_ريساورك_ضبط_بروبيرتي` | `webdav3.client.Resource.set_property` | دالة |
| `ويبداف_3_كلينت_ريساورك_كلين` | `webdav3.client.Resource.clean` | دالة |
| `ويبداف_3_كلينت_ريساورك_معلومات` | `webdav3.client.Resource.info` | دالة |
| `ويبداف_3_كلينت_ريساورك_موف` | `webdav3.client.Resource.move` | دالة |
| `ويبداف_3_كلينت_ريساورك_هل_دير` | `webdav3.client.Resource.is_dir` | دالة |
| `ويبداف_3_كلينت_ريساورك_ونبوبليش` | `webdav3.client.Resource.unpublish` | دالة |
| `ويبداف_3_كلينت_قفل_كلينت` | `webdav3.client.LockClient` | دالة |
| `ويبداف_3_كلينت_قفل_كلينت_جلب_هيديرس` | `webdav3.client.LockClient.get_headers` | دالة |
| `ويبداف_3_كلينت_كلينت` | `webdav3.client.Client` | دالة |
| `ويبداف_3_كلينت_كلينت_انسخ` | `webdav3.client.Client.copy` | دالة |
| `ويبداف_3_كلينت_كلينت_بوش` | `webdav3.client.Client.push` | دالة |
| `ويبداف_3_كلينت_كلينت_بول` | `webdav3.client.Client.pull` | دالة |
| `ويبداف_3_كلينت_كلينت_تزامن` | `webdav3.client.Client.sync` | دالة |
| `ويبداف_3_كلينت_كلينت_تشيك` | `webdav3.client.Client.check` | دالة |
| `ويبداف_3_كلينت_كلينت_جلب_بروبيرتي` | `webdav3.client.Client.get_property` | دالة |
| `ويبداف_3_كلينت_كلينت_جلب_فول_مسار` | `webdav3.client.Client.get_full_path` | دالة |
| `ويبداف_3_كلينت_كلينت_جلب_هيديرس` | `webdav3.client.Client.get_headers` | دالة |
| `ويبداف_3_كلينت_كلينت_جلب_ورل` | `webdav3.client.Client.get_url` | دالة |
| `ويبداف_3_كلينت_كلينت_دونلود` | `webdav3.client.Client.download` | دالة |
| `ويبداف_3_كلينت_كلينت_دونلود_اسينك` | `webdav3.client.Client.download_async` | دالة |
| `ويبداف_3_كلينت_كلينت_دونلود_تزامن` | `webdav3.client.Client.download_sync` | دالة |
| `ويبداف_3_كلينت_كلينت_دونلود_تكرار` | `webdav3.client.Client.download_iter` | دالة |
| `ويبداف_3_كلينت_كلينت_دونلود_ديريكتوري` | `webdav3.client.Client.download_directory` | دالة |
| `ويبداف_3_كلينت_كلينت_دونلود_فروم` | `webdav3.client.Client.download_from` | دالة |
| `ويبداف_3_كلينت_كلينت_دونلود_ملف` | `webdav3.client.Client.download_file` | دالة |
| `ويبداف_3_كلينت_كلينت_ريساورك` | `webdav3.client.Client.resource` | دالة |
| `ويبداف_3_كلينت_كلينت_ضبط_بروبيرتي` | `webdav3.client.Client.set_property` | دالة |
| `ويبداف_3_كلينت_كلينت_ضبط_بروبيرتي_باتش` | `webdav3.client.Client.set_property_batch` | دالة |
| `ويبداف_3_كلينت_كلينت_فاليد` | `webdav3.client.Client.valid` | دالة |
| `ويبداف_3_كلينت_كلينت_فري` | `webdav3.client.Client.free` | دالة |
| `ويبداف_3_كلينت_كلينت_قائمة` | `webdav3.client.Client.list` | دالة |
| `ويبداف_3_كلينت_كلينت_قفل` | `webdav3.client.Client.lock` | دالة |
| `ويبداف_3_كلينت_كلينت_كلين` | `webdav3.client.Client.clean` | دالة |
| `ويبداف_3_كلينت_كلينت_معلومات` | `webdav3.client.Client.info` | دالة |
| `ويبداف_3_كلينت_كلينت_مكدير` | `webdav3.client.Client.mkdir` | دالة |
| `ويبداف_3_كلينت_كلينت_موف` | `webdav3.client.Client.move` | دالة |
| `ويبداف_3_كلينت_كلينت_هل_دير` | `webdav3.client.Client.is_dir` | دالة |
| `ويبداف_3_كلينت_كلينت_هل_لوكال_مور_ريسينت` | `webdav3.client.Client.is_local_more_recent` | دالة |
| `ويبداف_3_كلينت_كلينت_وبلود` | `webdav3.client.Client.upload` | دالة |
| `ويبداف_3_كلينت_كلينت_وبلود_إلى` | `webdav3.client.Client.upload_to` | دالة |
| `ويبداف_3_كلينت_كلينت_وبلود_اسينك` | `webdav3.client.Client.upload_async` | دالة |
| `ويبداف_3_كلينت_كلينت_وبلود_تزامن` | `webdav3.client.Client.upload_sync` | دالة |
| `ويبداف_3_كلينت_كلينت_وبلود_تكرار` | `webdav3.client.Client.upload_iter` | دالة |
| `ويبداف_3_كلينت_كلينت_وبلود_ديريكتوري` | `webdav3.client.Client.upload_directory` | دالة |
| `ويبداف_3_كلينت_كلينت_وبلود_ملف` | `webdav3.client.Client.upload_file` | دالة |
| `ويبداف_3_كلينت_كلينت_يكسيكوت_ريكويست` | `webdav3.client.Client.execute_request` | دالة |
| `ويبداف_3_كلينت_ليستدير` | `webdav3.client.listdir` | دالة |
| `ويبداف_3_كلينت_وراب_كونيكتيون_خطأ` | `webdav3.client.wrap_connection_error` | دالة |
| `ويبداف_3_كلينت_ويب_داف_كسمل_وتيلس` | `webdav3.client.WebDavXmlUtils` | دالة |
| `ويبداف_3_كلينت_ويب_داف_كسمل_وتيلس_إنشاء_جلب_بروبيرتي_ريكويست_كونتينت` | `webdav3.client.WebDavXmlUtils.create_get_property_request_content` | دالة |
| `ويبداف_3_كلينت_ويب_داف_كسمل_وتيلس_إنشاء_ضبط_بروبيرتي_باتش_ريكويست_كونتينت` | `webdav3.client.WebDavXmlUtils.create_set_property_batch_request_content` | دالة |
| `ويبداف_3_كلينت_ويب_داف_كسمل_وتيلس_إنشاء_فري_سباك_ريكويست_كونتينت` | `webdav3.client.WebDavXmlUtils.create_free_space_request_content` | دالة |
| `ويبداف_3_كلينت_ويب_داف_كسمل_وتيلس_بارس_جلب_بروبيرتي_ريسبونس` | `webdav3.client.WebDavXmlUtils.parse_get_property_response` | دالة |
| `ويبداف_3_كلينت_ويب_داف_كسمل_وتيلس_بارس_جلب_قائمة_ريسبونس` | `webdav3.client.WebDavXmlUtils.parse_get_list_response` | دالة |
| `ويبداف_3_كلينت_ويب_داف_كسمل_وتيلس_بارس_جلب_قائمة_معلومات_ريسبونس` | `webdav3.client.WebDavXmlUtils.parse_get_list_info_response` | دالة |
| `ويبداف_3_كلينت_ويب_داف_كسمل_وتيلس_بارس_فري_سباك_ريسبونس` | `webdav3.client.WebDavXmlUtils.parse_free_space_response` | دالة |
| `ويبداف_3_كلينت_ويب_داف_كسمل_وتيلس_بارس_معلومات_ريسبونس` | `webdav3.client.WebDavXmlUtils.parse_info_response` | دالة |
| `ويبداف_3_كلينت_ويب_داف_كسمل_وتيلس_بارس_هل_دير_ريسبونس` | `webdav3.client.WebDavXmlUtils.parse_is_dir_response` | دالة |
| `ويبداف_3_كلينت_ويب_داف_كسمل_وتيلس_جلب_معلومات_فروم_ريسبونس` | `webdav3.client.WebDavXmlUtils.get_info_from_response` | دالة |
| `ويبداف_3_كلينت_ويب_داف_كسمل_وتيلس_يتري_إلى_نص` | `webdav3.client.WebDavXmlUtils.etree_to_string` | دالة |
| `ويبداف_3_كلينت_ويب_داف_كسمل_وتيلس_يكستراكت_ريسبونس_فور_مسار` | `webdav3.client.WebDavXmlUtils.extract_response_for_path` | دالة |
| `ويبداف_3_كونيكتيون_كونيكتيون_سيتينجس` | `webdav3.connection.ConnectionSettings` | دالة |
| `ويبداف_3_كونيكتيون_كونيكتيون_سيتينجس_فاليد` | `webdav3.connection.ConnectionSettings.valid` | دالة |
| `ويبداف_3_كونيكتيون_كونيكتيون_سيتينجس_هل_فاليد` | `webdav3.connection.ConnectionSettings.is_valid` | دالة |
| `ويبداف_3_كونيكتيون_ويب_DAV_سيتينجس` | `webdav3.connection.WebDAVSettings` | دالة |
| `ويبداف_3_كونيكتيون_ويب_DAV_سيتينجس_هل_فاليد` | `webdav3.connection.WebDAVSettings.is_valid` | دالة |
| `ويبداف_3_ورن_ورن` | `webdav3.urn.Urn` | دالة |
| `ويبداف_3_ورن_ورن_بارينت` | `webdav3.urn.Urn.parent` | دالة |
| `ويبداف_3_ورن_ورن_فيلينام` | `webdav3.urn.Urn.filename` | دالة |
| `ويبداف_3_ورن_ورن_كوت` | `webdav3.urn.Urn.quote` | دالة |
| `ويبداف_3_ورن_ورن_كومبار_مسار` | `webdav3.urn.Urn.compare_path` | دالة |
| `ويبداف_3_ورن_ورن_مسار` | `webdav3.urn.Urn.path` | دالة |
| `ويبداف_3_ورن_ورن_نورماليز_مسار` | `webdav3.urn.Urn.normalize_path` | دالة |
| `ويبداف_3_ورن_ورن_نيستينج_ليفيل` | `webdav3.urn.Urn.nesting_level` | دالة |
| `ويبداف_3_ورن_ورن_هل_دير` | `webdav3.urn.Urn.is_dir` | دالة |
| `ويبداف_3_يكسيبتيونس_خيار_نوت_فاليد` | `webdav3.exceptions.OptionNotValid` | دالة |
| `ويبداف_3_يكسيبتيونس_ريساورك_لوكيد` | `webdav3.exceptions.ResourceLocked` | دالة |
| `ويبداف_3_يكسيبتيونس_ريسبونس_خطأ_كود` | `webdav3.exceptions.ResponseErrorCode` | دالة |
| `ويبداف_3_يكسيبتيونس_ريموت_بارينت_نوت_فاوند` | `webdav3.exceptions.RemoteParentNotFound` | دالة |
| `ويبداف_3_يكسيبتيونس_ريموت_ريساورك_نوت_فاوند` | `webdav3.exceptions.RemoteResourceNotFound` | دالة |
| `ويبداف_3_يكسيبتيونس_سيرتيفيكات_نوت_فاليد` | `webdav3.exceptions.CertificateNotValid` | دالة |
| `ويبداف_3_يكسيبتيونس_كونيكتيون_استثناء` | `webdav3.exceptions.ConnectionException` | دالة |
| `ويبداف_3_يكسيبتيونس_لوكال_ريساورك_نوت_فاوند` | `webdav3.exceptions.LocalResourceNotFound` | دالة |
| `ويبداف_3_يكسيبتيونس_ميثود_نوت_سوبورتيد` | `webdav3.exceptions.MethodNotSupported` | دالة |
| `ويبداف_3_يكسيبتيونس_نو_كونيكتيون` | `webdav3.exceptions.NoConnection` | دالة |
| `ويبداف_3_يكسيبتيونس_نوت_فاليد` | `webdav3.exceptions.NotValid` | دالة |
| `ويبداف_3_يكسيبتيونس_نوت_فاوند` | `webdav3.exceptions.NotFound` | دالة |
| `ويبداف_3_يكسيبتيونس_نوت_كونيكتيون` | `webdav3.exceptions.NotConnection` | دالة |
| `ويبداف_3_يكسيبتيونس_نوت_يناوغ_سباك` | `webdav3.exceptions.NotEnoughSpace` | دالة |
| `ويبداف_3_يكسيبتيونس_ويب_داف_استثناء` | `webdav3.exceptions.WebDavException` | دالة |

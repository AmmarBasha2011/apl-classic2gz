"""مولّد تلقائياً — مكتبة classic2gz لـ APL.

مكتبة classic2gz للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية classic2gz، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CLASSIC2GZ_FUNCS = {
    "كلاسيك_2_جز_بريدج_بريدج_ينتري": "classic2gz.bridge.BridgeEntry",
    "كلاسيك_2_جز_بريدج_ريندير": "classic2gz.bridge.render",
    "كلاسيك_2_جز_بريدج_كومبليت": "classic2gz.bridge.complete",
    "كلاسيك_2_جز_ترانسفورمس_بلوجين_يديت": "classic2gz.transforms.PluginEdit",
    "كلاسيك_2_جز_ترانسفورمس_بلوجين_يديت_أسقط": "classic2gz.transforms.PluginEdit.drop",
    "كلاسيك_2_جز_ترانسفورمس_بلوجين_يديت_أضف": "classic2gz.transforms.PluginEdit.add",
    "كلاسيك_2_جز_ترانسفورمس_بلوجين_يديت_أضف_بعد": "classic2gz.transforms.PluginEdit.add_after",
    "كلاسيك_2_جز_ترانسفورمس_بلوجين_يديت_ألحق_ينسيد": "classic2gz.transforms.PluginEdit.append_inside",
    "كلاسيك_2_جز_ترانسفورمس_بلوجين_يديت_أول": "classic2gz.transforms.PluginEdit.first",
    "كلاسيك_2_جز_ترانسفورمس_بلوجين_يديت_بريدج_توبيك": "classic2gz.transforms.PluginEdit.bridge_topic",
    "كلاسيك_2_جز_ترانسفورمس_بلوجين_يديت_تشيلدرين": "classic2gz.transforms.PluginEdit.children",
    "كلاسيك_2_جز_ترانسفورمس_بلوجين_يديت_ريبلاك_روس_بلوك": "classic2gz.transforms.PluginEdit.replace_ros_block",
    "كلاسيك_2_جز_ترانسفورمس_بلوجين_يديت_ريتارجيت": "classic2gz.transforms.PluginEdit.retarget",
    "كلاسيك_2_جز_ترانسفورمس_بلوجين_يديت_رينام": "classic2gz.transforms.PluginEdit.rename",
    "كلاسيك_2_جز_ترانسفورمس_بلوجين_يديت_سطر_من": "classic2gz.transforms.PluginEdit.line_of",
    "كلاسيك_2_جز_ترانسفورمس_بلوجين_يديت_ضبط_نص": "classic2gz.transforms.PluginEdit.set_text",
    "كلاسيك_2_جز_ترانسفورمس_بلوجين_يديت_فينيش": "classic2gz.transforms.PluginEdit.finish",
    "كلاسيك_2_جز_ترانسفورمس_بلوجين_يديت_كيب": "classic2gz.transforms.PluginEdit.keep",
    "كلاسيك_2_جز_ترانسفورمس_بلوجين_يديت_نوت": "classic2gz.transforms.PluginEdit.note",
    "كلاسيك_2_جز_ترانسفورمس_بلوكير": "classic2gz.transforms.blocker",
    "كلاسيك_2_جز_ترانسفورمس_جوينت_حالة_بوبليشير": "classic2gz.transforms.joint_state_publisher",
    "كلاسيك_2_جز_ترانسفورمس_ديف_دريف": "classic2gz.transforms.diff_drive",
    "كلاسيك_2_جز_ترانسفورمس_روس_ناميس": "classic2gz.transforms.RosNames",
    "كلاسيك_2_جز_ترانسفورمس_روس_ناميس_ريبورت_ونوسيد": "classic2gz.transforms.RosNames.report_unused",
    "كلاسيك_2_جز_ترانسفورمس_روس_ناميس_ريسولف": "classic2gz.transforms.RosNames.resolve",
    "كلاسيك_2_جز_ترانسفورمس_روس_ناميس_سام": "classic2gz.transforms.RosNames.same",
    "كلاسيك_2_جز_ترانسفورمس_ري_سينسور": "classic2gz.transforms.ray_sensor",
    "كلاسيك_2_جز_ترانسفورمس_سينسور_يديت": "classic2gz.transforms.SensorEdit",
    "كلاسيك_2_جز_ترانسفورمس_سينسور_يديت_استهلك": "classic2gz.transforms.SensorEdit.consume",
    "كلاسيك_2_جز_ترانسفورمس_سينسور_يديت_بوت": "classic2gz.transforms.SensorEdit.put",
    "كلاسيك_2_جز_ترانسفورمس_سينسور_يديت_ريكوير": "classic2gz.transforms.SensorEdit.require",
    "كلاسيك_2_جز_ترانسفورمس_سينسور_يديت_ضبط_ور_أضف": "classic2gz.transforms.SensorEdit.set_or_add",
    "كلاسيك_2_جز_ترانسفورمس_سينسور_يديت_فرام": "classic2gz.transforms.SensorEdit.frame",
    "كلاسيك_2_جز_ترانسفورمس_سينسور_يديت_فينيش": "classic2gz.transforms.SensorEdit.finish",
    "كلاسيك_2_جز_ترانسفورمس_كاميرا": "classic2gz.transforms.camera",
    "كلاسيك_2_جز_ترانسفورمس_نوت": "classic2gz.transforms.Note",
    "كلاسيك_2_جز_ترانسفورمس_نيجات": "classic2gz.transforms.negate",
    "كلاسيك_2_جز_ترانسفورمس_هالف": "classic2gz.transforms.halve",
    "كلاسيك_2_جز_ترانسفورمس_يمو_سينسور": "classic2gz.transforms.imu_sensor",
    "كلاسيك_2_جز_ترانسفورمس_ينكلوسينج_سينسور": "classic2gz.transforms.enclosing_sensor",
    "كلاسيك_2_جز_روسناميس_رول": "classic2gz.rosnames.Rule",
    "كلاسيك_2_جز_روسناميس_نود_ناميس": "classic2gz.rosnames.NodeNames",
    "كلاسيك_2_جز_روسناميس_نود_ناميس_بويلد": "classic2gz.rosnames.NodeNames.build",
    "كلاسيك_2_جز_روسناميس_نود_ناميس_ريسولف": "classic2gz.rosnames.NodeNames.resolve",
    "كلاسيك_2_جز_روسناميس_نود_ناميس_ونوسيد_روليس": "classic2gz.rosnames.NodeNames.unused_rules",
    "كلاسيك_2_جز_روسناميس_نود_ناميس_يكسباند": "classic2gz.rosnames.NodeNames.expand",
    "كلاسيك_2_جز_روسناميس_ويلدكارد_رول": "classic2gz.rosnames.wildcard_rule",
    "كلاسيك_2_جز_روسناميس_يملك_سوبستيتوتيون": "classic2gz.rosnames.has_substitution",
    "كلاسيك_2_جز_ريبورت_ريندير_جسون": "classic2gz.report.render_json",
    "كلاسيك_2_جز_ريبورت_ريندير_شاريد_بريدج": "classic2gz.report.render_shared_bridge",
    "كلاسيك_2_جز_ريبورت_ريندير_ميجراتيون": "classic2gz.report.render_migration",
    "كلاسيك_2_جز_ريبورت_ريندير_نص": "classic2gz.report.render_text",
    "كلاسيك_2_جز_ساورك_ابلي_يديتس": "classic2gz.source.apply_edits",
    "كلاسيك_2_جز_ساورك_ساورك_طبّق": "classic2gz.source.SourceMap",
    "كلاسيك_2_جز_ساورك_ساورك_طبّق_احذف": "classic2gz.source.SourceMap.delete",
    "كلاسيك_2_جز_ساورك_ساورك_طبّق_بدء_تاج": "classic2gz.source.SourceMap.start_tag",
    "كلاسيك_2_جز_ساورك_ساورك_طبّق_خطأ": "classic2gz.source.SourceMapError",
    "كلاسيك_2_جز_ساورك_ساورك_طبّق_رينام": "classic2gz.source.SourceMap.rename",
    "كلاسيك_2_جز_ساورك_ساورك_طبّق_سبان": "classic2gz.source.SourceMap.span",
    "كلاسيك_2_جز_ساورك_ساورك_طبّق_سطر_من": "classic2gz.source.SourceMap.line_of",
    "كلاسيك_2_جز_ساورك_ساورك_طبّق_ضبط_اتريبوتيس": "classic2gz.source.SourceMap.set_attributes",
    "كلاسيك_2_جز_ساورك_ساورك_طبّق_ضبط_نص": "classic2gz.source.SourceMap.set_text",
    "كلاسيك_2_جز_ساورك_ساورك_طبّق_كامل_أسطر": "classic2gz.source.SourceMap.whole_lines",
    "كلاسيك_2_جز_ساورك_ساورك_طبّق_نهاية_تاج": "classic2gz.source.SourceMap.end_tag",
    "كلاسيك_2_جز_ساورك_ساورك_طبّق_هل_يمبتي_تاج": "classic2gz.source.SourceMap.is_empty_tag",
    "كلاسيك_2_جز_ساورك_ساورك_طبّق_يندينت": "classic2gz.source.SourceMap.indent",
    "كلاسيك_2_جز_ساورك_سبان": "classic2gz.source.Span",
    "كلاسيك_2_جز_ساورك_يديت": "classic2gz.source.Edit",
    "كلاسيك_2_جز_سكان_سكان_مسار": "classic2gz.scan.scan_path",
    "كلاسيك_2_جز_فيندينجس_ستاتوس": "classic2gz.findings.Status",
    "كلاسيك_2_جز_فيندينجس_سكان_نتيجة": "classic2gz.findings.ScanResult",
    "كلاسيك_2_جز_فيندينجس_سكان_نتيجة_كاونتس": "classic2gz.findings.ScanResult.counts",
    "كلاسيك_2_جز_فيندينجس_سكوب": "classic2gz.findings.Scope",
    "كلاسيك_2_جز_فيندينجس_سكوب_سكيب": "classic2gz.findings.Scope.skip",
    "كلاسيك_2_جز_فيندينجس_فيندينج": "classic2gz.findings.Finding",
    "كلاسيك_2_جز_فيندينجس_فيندينج_إلى_قاموس": "classic2gz.findings.Finding.to_dict",
    "كلاسيك_2_جز_فيندينجس_لابيل": "classic2gz.findings.Label",
    "كلاسيك_2_جز_كسمليو_بارس": "classic2gz.xmlio.parse",
    "كلاسيك_2_جز_كسمليو_بارس_نص": "classic2gz.xmlio.parse_text",
    "كلاسيك_2_جز_كسمليو_كساكرو_كونتيكست": "classic2gz.xmlio.xacro_context",
    "كلاسيك_2_جز_كسمليو_لوكال_اسم": "classic2gz.xmlio.local_name",
    "كلاسيك_2_جز_كسمليو_نص_من": "classic2gz.xmlio.text_of",
    "كلاسيك_2_جز_كسمليو_هل_كساكرو": "classic2gz.xmlio.is_xacro",
    "كلاسيك_2_جز_كسمليو_يملك_سوبستيتوتيون": "classic2gz.xmlio.has_substitution",
    "كلاسيك_2_جز_كسمليو_ين_كونديتيونال": "classic2gz.xmlio.in_conditional",
    "كلاسيك_2_جز_كلي_افتراضي_بريدج_مسار": "classic2gz.cli.default_bridge_path",
    "كلاسيك_2_جز_كلي_بويلد_بارسير": "classic2gz.cli.build_parser",
    "كلاسيك_2_جز_كلي_مين": "classic2gz.cli.main",
    "كلاسيك_2_جز_كنوليدج_بلوجين_رول": "classic2gz.knowledge.PluginRule",
    "كلاسيك_2_جز_كنوليدج_بلوجين_مفتاح": "classic2gz.knowledge.plugin_key",
    "كلاسيك_2_جز_كنوليدج_لوسي_بارام": "classic2gz.knowledge.LossyParam",
    "كلاسيك_2_جز_كنوليدج_لوسي_بارام_ابليس": "classic2gz.knowledge.LossyParam.applies",
    "كلاسيك_2_جز_كنوليدج_نص_رول": "classic2gz.knowledge.TextRule",
    "كلاسيك_2_جز_كنوليدج_هل_وفيسيال_موديرن_بلوجين": "classic2gz.knowledge.is_official_modern_plugin",
    "كلاسيك_2_جز_ميجرات_ميجرات_ملف": "classic2gz.migrate.migrate_file",
    "كلاسيك_2_جز_ميجرات_ميجرات_نص": "classic2gz.migrate.migrate_text",
    "كلاسيك_2_جز_ميجرات_ميجراتيون_ريفوسيد": "classic2gz.migrate.MigrationRefused",
    "كلاسيك_2_جز_ميجرات_ميجراتيون_نتيجة": "classic2gz.migrate.MigrationResult",
    "كلاسيك_2_جز_والك_كلاسيفي": "classic2gz.walk.classify",
    "كلاسيك_2_جز_والك_كيند": "classic2gz.walk.Kind",
    "كلاسيك_2_جز_والك_والك": "classic2gz.walk.walk",
    "كلاسيك_2_جز_والك_والكيد": "classic2gz.walk.Walked",
    "كلاسيك_2_جز_والك_يكسكلوسيون_ريسون": "classic2gz.walk.exclusion_reason",
    "كلاسيك_2_جز_يفيدينك_أضف_كب": "classic2gz.evidence.add_cpp",
    "كلاسيك_2_جز_يفيدينك_أضف_كماك": "classic2gz.evidence.add_cmake",
    "كلاسيك_2_جز_يفيدينك_باسيس": "classic2gz.evidence.Basis",
    "كلاسيك_2_جز_يفيدينك_باسيس_ديسكريب": "classic2gz.evidence.Basis.describe",
    "كلاسيك_2_جز_يفيدينك_ساورك_فهرس": "classic2gz.evidence.SourceIndex",
    "كلاسيك_2_جز_يفيدينك_ساورك_فهرس_فور_بلوجين": "classic2gz.evidence.SourceIndex.for_plugin",
}

CLASSIC2GZ_CONSTS = {
    "كلاسيك_2_جز_بريدج_GZ_TO_ROS": "classic2gz.bridge.GZ_TO_ROS",
    "كلاسيك_2_جز_بريدج_ROS_TO_GZ": "classic2gz.bridge.ROS_TO_GZ",
    "كلاسيك_2_جز_ترانسفورمس_GZ_TO_ROS": "classic2gz.transforms.GZ_TO_ROS",
    "كلاسيك_2_جز_ترانسفورمس_INFO": "classic2gz.transforms.INFO",
    "كلاسيك_2_جز_ترانسفورمس_ROS_TO_GZ": "classic2gz.transforms.ROS_TO_GZ",
    "كلاسيك_2_جز_ترانسفورمس_WORLD_سيستيمس_NOTE": "classic2gz.transforms.WORLD_SYSTEMS_NOTE",
    "كلاسيك_2_جز_ترانسفورمس_تشانجيد": "classic2gz.transforms.CHANGED",
    "كلاسيك_2_جز_ترانسفورمس_ريفيو": "classic2gz.transforms.REVIEW",
    "كلاسيك_2_جز_ترانسفورمس_ريكويريد": "classic2gz.transforms.REQUIRED",
    "كلاسيك_2_جز_ترانسفورمس_سكيبيد": "classic2gz.transforms.SKIPPED",
    "كلاسيك_2_جز_ريبورت_INFO": "classic2gz.report.INFO",
    "كلاسيك_2_جز_ريبورت_تشانجيد": "classic2gz.report.CHANGED",
    "كلاسيك_2_جز_ريبورت_ريفيو": "classic2gz.report.REVIEW",
    "كلاسيك_2_جز_ريبورت_ريكويريد": "classic2gz.report.REQUIRED",
    "كلاسيك_2_جز_ريبورت_ستشيما_فيرسيون": "classic2gz.report.SCHEMA_VERSION",
    "كلاسيك_2_جز_ريبورت_سكيبيد": "classic2gz.report.SKIPPED",
    "كلاسيك_2_جز_سكان_MAX_BYTES": "classic2gz.scan.MAX_BYTES",
    "كلاسيك_2_جز_فيندينجس_ستاتوس_CLEAN": "classic2gz.findings.Status.CLEAN",
    "كلاسيك_2_جز_فيندينجس_ستاتوس_فيندينجس": "classic2gz.findings.Status.FINDINGS",
    "كلاسيك_2_جز_فيندينجس_ستاتوس_ينكومبليت": "classic2gz.findings.Status.INCOMPLETE",
    "كلاسيك_2_جز_فيندينجس_لابيل_AUTO": "classic2gz.findings.Label.AUTO",
    "كلاسيك_2_جز_فيندينجس_لابيل_اسيستيد": "classic2gz.findings.Label.ASSISTED",
    "كلاسيك_2_جز_فيندينجس_لابيل_مانوال": "classic2gz.findings.Label.MANUAL",
    "كلاسيك_2_جز_فيندينجس_لابيل_ونريسولفيد": "classic2gz.findings.Label.UNRESOLVED",
    "كلاسيك_2_جز_كلي_EXIT_CLEAN": "classic2gz.cli.EXIT_CLEAN",
    "كلاسيك_2_جز_كلي_EXIT_ERROR": "classic2gz.cli.EXIT_ERROR",
    "كلاسيك_2_جز_كلي_EXIT_USAGE": "classic2gz.cli.EXIT_USAGE",
    "كلاسيك_2_جز_كلي_EXIT_تشانجيس_بيندينج": "classic2gz.cli.EXIT_CHANGES_PENDING",
    "كلاسيك_2_جز_كلي_EXIT_ريفوسيد": "classic2gz.cli.EXIT_REFUSED",
    "كلاسيك_2_جز_كلي_EXIT_فيندينجس": "classic2gz.cli.EXIT_FINDINGS",
    "كلاسيك_2_جز_كلي_EXIT_ينكومبليت": "classic2gz.cli.EXIT_INCOMPLETE",
    "كلاسيك_2_جز_كنوليدج_GUIDE": "classic2gz.knowledge.GUIDE",
    "كلاسيك_2_جز_كنوليدج_GZ_DIFF_DRIVE": "classic2gz.knowledge.GZ_DIFF_DRIVE",
    "كلاسيك_2_جز_كنوليدج_GZ_IMU": "classic2gz.knowledge.GZ_IMU",
    "كلاسيك_2_جز_كنوليدج_GZ_JOINT_ستاتيس": "classic2gz.knowledge.GZ_JOINT_STATES",
    "كلاسيك_2_جز_كنوليدج_GZ_ROS2_كونترول": "classic2gz.knowledge.GZ_ROS2_CONTROL",
    "كلاسيك_2_جز_كنوليدج_ROS_GZ": "classic2gz.knowledge.ROS_GZ",
    "كلاسيك_2_جز_كنوليدج_ROS_GZ_بريدج": "classic2gz.knowledge.ROS_GZ_BRIDGE",
    "كلاسيك_2_جز_كنوليدج_بلوجين_بورتينج": "classic2gz.knowledge.PLUGIN_PORTING",
    "كلاسيك_2_جز_كنوليدج_كلاسيك_DIFF_DRIVE": "classic2gz.knowledge.CLASSIC_DIFF_DRIVE",
    "كلاسيك_2_جز_كنوليدج_كلاسيك_JOINT_ستاتيس": "classic2gz.knowledge.CLASSIC_JOINT_STATES",
    "كلاسيك_2_جز_كنوليدج_كلاسيك_ساورك": "classic2gz.knowledge.CLASSIC_SOURCE",
    "كلاسيك_2_جز_كنوليدج_كومباريسون": "classic2gz.knowledge.COMPARISON",
    "كلاسيك_2_جز_كنوليدج_ماتيريالس": "classic2gz.knowledge.MATERIALS",
    "كلاسيك_2_جز_ميجرات_MAX_BYTES": "classic2gz.migrate.MAX_BYTES",
    "كلاسيك_2_جز_ميجرات_ريكويريد": "classic2gz.migrate.REQUIRED",
    "كلاسيك_2_جز_ميجرات_سكيبيد": "classic2gz.migrate.SKIPPED",
    "كلاسيك_2_جز_يفيدينك_كلاسيك": "classic2gz.evidence.CLASSIC",
    "كلاسيك_2_جز_يفيدينك_موديرن": "classic2gz.evidence.MODERN",
}

IMPORT_MODULES = ['classic2gz', 'classic2gz.bridge', 'classic2gz.cli', 'classic2gz.evidence', 'classic2gz.findings', 'classic2gz.knowledge', 'classic2gz.migrate', 'classic2gz.report', 'classic2gz.rosnames', 'classic2gz.scan', 'classic2gz.source', 'classic2gz.transforms', 'classic2gz.walk', 'classic2gz.xmlio']
IMPORT_CHECK = r"(?<![\w.])(?:classic2gz)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CLASSIC2GZ_HELP = [
    "# classic2gz - مكتبة classic2gz للغة APL",
]

_CLASSIC2GZ_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _classic2gz_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CLASSIC2GZ_CONSTS:
        return CLASSIC2GZ_CONSTS[word]
    if word in CLASSIC2GZ_FUNCS:
        return CLASSIC2GZ_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CLASSIC2GZ_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CLASSIC2GZ_TOKEN.sub(_classic2gz_replace, text)

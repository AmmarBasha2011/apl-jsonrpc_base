# مكتبة jsonrpc_base للغة APL

مكتبة jsonrpc_base للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `jsonrpc_base`.

## التثبيت

```
عمار مكتبة تحميل jsonrpc_base
```

أو من داخل مشروعك:

```apl
استورد jsonrpc_base
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `jsonrpc_base`، فلازم تكون متسطبة:

```
pip install jsonrpc-base
```

## الكلمات اللي بتضيفها

**19 عنصراً عربياً** (الدوال: 19، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جسونربك_أساس_جسونربك_بروتوكول_خطأ` | `jsonrpc_base.jsonrpc.ProtocolError` | دالة |
| `جسونربك_أساس_جسونربك_ترانسبورت_خطأ` | `jsonrpc_base.jsonrpc.TransportError` | دالة |
| `جسونربك_أساس_جسونربك_جسونربك_خطأ` | `jsonrpc_base.jsonrpc.JSONRPCError` | دالة |
| `جسونربك_أساس_جسونربك_ريسبونس` | `jsonrpc_base.jsonrpc.Response` | دالة |
| `جسونربك_أساس_جسونربك_ريسبونس_بارس_ريسبونس` | `jsonrpc_base.jsonrpc.Response.parse_response` | دالة |
| `جسونربك_أساس_جسونربك_ريسبونس_سيرياليز` | `jsonrpc_base.jsonrpc.Response.serialize` | دالة |
| `جسونربك_أساس_جسونربك_ريكويست` | `jsonrpc_base.jsonrpc.Request` | دالة |
| `جسونربك_أساس_جسونربك_ريكويست_بارس` | `jsonrpc_base.jsonrpc.Request.parse` | دالة |
| `جسونربك_أساس_جسونربك_ريكويست_بارس_ريسبونس` | `jsonrpc_base.jsonrpc.Request.parse_response` | دالة |
| `جسونربك_أساس_جسونربك_ريكويست_جلب_ارجس` | `jsonrpc_base.jsonrpc.Request.get_args` | دالة |
| `جسونربك_أساس_جسونربك_ريكويست_سيرياليز` | `jsonrpc_base.jsonrpc.Request.serialize` | دالة |
| `جسونربك_أساس_جسونربك_سيرفير` | `jsonrpc_base.jsonrpc.Server` | دالة |
| `جسونربك_أساس_جسونربك_سيرفير_اسينك_ريسيف_ريكويست` | `jsonrpc_base.jsonrpc.Server.async_receive_request` | دالة |
| `جسونربك_أساس_جسونربك_سيرفير_ريسيف_ريكويست` | `jsonrpc_base.jsonrpc.Server.receive_request` | دالة |
| `جسونربك_أساس_جسونربك_سيرفير_سيند_ميساج` | `jsonrpc_base.jsonrpc.Server.send_message` | دالة |
| `جسونربك_أساس_جسونربك_ميثود` | `jsonrpc_base.jsonrpc.Method` | دالة |
| `جسونربك_أساس_جسونربك_ميساج` | `jsonrpc_base.jsonrpc.Message` | دالة |
| `جسونربك_أساس_جسونربك_ميساج_بارس_ريسبونس` | `jsonrpc_base.jsonrpc.Message.parse_response` | دالة |
| `جسونربك_أساس_جسونربك_ميساج_سيرياليز` | `jsonrpc_base.jsonrpc.Message.serialize` | دالة |

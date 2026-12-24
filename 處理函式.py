"""處理函式.py — 本組的處理函式（報告要寫出這個檔名）
{
  "nbformat": 4,
  "nbformat_minor": 0,
  "metadata": {
    "colab": {
      "provenance": []
    },
    "kernelspec": {
      "name": "python3",
      "display_name": "Python 3"
    },
    "language_info": {
      "name": "python"
    }
  },
  "cells": [
    {
      "cell_type": "code",
      "execution_count": null,
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/",
          "height": 510
        },
        "id": "Zr09_6G_MWRA",
        "outputId": "61e3f865-7591-445e-e03e-82ef43a0a75a"
      },
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "=== 資料字典預覽 ===\n"
          ]
        },
        {
          "output_type": "display_data",
          "data": {
            "text/plain": [
              "                             資料檔案              欄名                     型態  缺值數  \\\n",
              "0         cgm_dirty.csv (1001號原始)            date  日期時間 (字串轉 datetime64)    0   \n",
              "1         cgm_dirty.csv (1001號原始)             CGM           數字 (float64)    0   \n",
              "2         cgm_dirty.csv (1001號原始)  Dietary intake            文字 (object)  648   \n",
              "3  cgm_one_patient.csv (1001號清理後)              時間  日期時間 (字串轉 datetime64)    0   \n",
              "4  cgm_one_patient.csv (1001號清理後)              血糖           數字 (float64)    0   \n",
              "5    cgm_patient_b.csv (1006號對照組)              時間  日期時間 (字串轉 datetime64)    0   \n",
              "6    cgm_patient_b.csv (1006號對照組)              血糖           數字 (float64)    0   \n",
              "\n",
              "   可用列數                      單位                            這一欄是什麼  \\\n",
              "0   658  無（YYYY-MM-DD HH:MM:SS）  第 1001 號病患 CGM 量測時間戳記（每 15 分鐘一筆）   \n",
              "1   658                   mg/dL                   連續血糖感測器量測之血糖濃度值   \n",
              "2    10                g（文字含克數）                     病患飲食內容與食物重量紀錄   \n",
              "3   658     無（YYYY-MM-DD HH:MM）             CGM 量測時間戳記（每 15 分鐘一筆）   \n",
              "4   658                   mg/dL               連續血糖濃度值（四捨五入至小數第一位）   \n",
              "5  1236     無（YYYY-MM-DD HH:MM）             CGM 量測時間戳記（每 15 分鐘一筆）   \n",
              "6  1236                   mg/dL               連續血糖濃度值（四捨五入至小數第一位）   \n",
              "\n",
              "                                 缺值原本怎麼寫  \\\n",
              "0                                      無   \n",
              "1                                      無   \n",
              "2  「未記錄」(636筆)、「data not available」(12筆)   \n",
              "3                                      無   \n",
              "4                                      無   \n",
              "5                                      無   \n",
              "6                                      無   \n",
              "\n",
              "                                       數值分布與範圍摘要  \n",
              "0  起訖: 2021-07-30 16:43:00 ~ 2021-08-06 12:58:00  \n",
              "1                    範圍: 48.6 ~ 307.8, 平均: 196.8  \n",
              "2                                  不重複有效類別: 10 種  \n",
              "3        起訖: 2021-07-30 16:43 ~ 2021-08-06 12:58  \n",
              "4                    範圍: 48.6 ~ 307.8, 平均: 196.8  \n",
              "5        起訖: 2021-01-14 18:39 ~ 2021-01-27 15:24  \n",
              "6                    範圍: 39.6 ~ 340.2, 平均: 156.4  "
            ],
            "text/html": [
              "\n",
              "  <div id=\"df-26577872-1e6c-4e29-a70c-0a31e03d443e\" class=\"colab-df-container\">\n",
              "    <div>\n",
              "<style scoped>\n",
              "    .dataframe tbody tr th:only-of-type {\n",
              "        vertical-align: middle;\n",
              "    }\n",
              "\n",
              "    .dataframe tbody tr th {\n",
              "        vertical-align: top;\n",
              "    }\n",
              "\n",
              "    .dataframe thead th {\n",
              "        text-align: right;\n",
              "    }\n",
              "</style>\n",
              "<table border=\"1\" class=\"dataframe\">\n",
              "  <thead>\n",
              "    <tr style=\"text-align: right;\">\n",
              "      <th></th>\n",
              "      <th>資料檔案</th>\n",
              "      <th>欄名</th>\n",
              "      <th>型態</th>\n",
              "      <th>缺值數</th>\n",
              "      <th>可用列數</th>\n",
              "      <th>單位</th>\n",
              "      <th>這一欄是什麼</th>\n",
              "      <th>缺值原本怎麼寫</th>\n",
              "      <th>數值分布與範圍摘要</th>\n",
              "    </tr>\n",
              "  </thead>\n",
              "  <tbody>\n",
              "    <tr>\n",
              "      <th>0</th>\n",
              "      <td>cgm_dirty.csv (1001號原始)</td>\n",
              "      <td>date</td>\n",
              "      <td>日期時間 (字串轉 datetime64)</td>\n",
              "      <td>0</td>\n",
              "      <td>658</td>\n",
              "      <td>無（YYYY-MM-DD HH:MM:SS）</td>\n",
              "      <td>第 1001 號病患 CGM 量測時間戳記（每 15 分鐘一筆）</td>\n",
              "      <td>無</td>\n",
              "      <td>起訖: 2021-07-30 16:43:00 ~ 2021-08-06 12:58:00</td>\n",
              "    </tr>\n",
              "    <tr>\n",
              "      <th>1</th>\n",
              "      <td>cgm_dirty.csv (1001號原始)</td>\n",
              "      <td>CGM</td>\n",
              "      <td>數字 (float64)</td>\n",
              "      <td>0</td>\n",
              "      <td>658</td>\n",
              "      <td>mg/dL</td>\n",
              "      <td>連續血糖感測器量測之血糖濃度值</td>\n",
              "      <td>無</td>\n",
              "      <td>範圍: 48.6 ~ 307.8, 平均: 196.8</td>\n",
              "    </tr>\n",
              "    <tr>\n",
              "      <th>2</th>\n",
              "      <td>cgm_dirty.csv (1001號原始)</td>\n",
              "      <td>Dietary intake</td>\n",
              "      <td>文字 (object)</td>\n",
              "      <td>648</td>\n",
              "      <td>10</td>\n",
              "      <td>g（文字含克數）</td>\n",
              "      <td>病患飲食內容與食物重量紀錄</td>\n",
              "      <td>「未記錄」(636筆)、「data not available」(12筆)</td>\n",
              "      <td>不重複有效類別: 10 種</td>\n",
              "    </tr>\n",
              "    <tr>\n",
              "      <th>3</th>\n",
              "      <td>cgm_one_patient.csv (1001號清理後)</td>\n",
              "      <td>時間</td>\n",
              "      <td>日期時間 (字串轉 datetime64)</td>\n",
              "      <td>0</td>\n",
              "      <td>658</td>\n",
              "      <td>無（YYYY-MM-DD HH:MM）</td>\n",
              "      <td>CGM 量測時間戳記（每 15 分鐘一筆）</td>\n",
              "      <td>無</td>\n",
              "      <td>起訖: 2021-07-30 16:43 ~ 2021-08-06 12:58</td>\n",
              "    </tr>\n",
              "    <tr>\n",
              "      <th>4</th>\n",
              "      <td>cgm_one_patient.csv (1001號清理後)</td>\n",
              "      <td>血糖</td>\n",
              "      <td>數字 (float64)</td>\n",
              "      <td>0</td>\n",
              "      <td>658</td>\n",
              "      <td>mg/dL</td>\n",
              "      <td>連續血糖濃度值（四捨五入至小數第一位）</td>\n",
              "      <td>無</td>\n",
              "      <td>範圍: 48.6 ~ 307.8, 平均: 196.8</td>\n",
              "    </tr>\n",
              "    <tr>\n",
              "      <th>5</th>\n",
              "      <td>cgm_patient_b.csv (1006號對照組)</td>\n",
              "      <td>時間</td>\n",
              "      <td>日期時間 (字串轉 datetime64)</td>\n",
              "      <td>0</td>\n",
              "      <td>1236</td>\n",
              "      <td>無（YYYY-MM-DD HH:MM）</td>\n",
              "      <td>CGM 量測時間戳記（每 15 分鐘一筆）</td>\n",
              "      <td>無</td>\n",
              "      <td>起訖: 2021-01-14 18:39 ~ 2021-01-27 15:24</td>\n",
              "    </tr>\n",
              "    <tr>\n",
              "      <th>6</th>\n",
              "      <td>cgm_patient_b.csv (1006號對照組)</td>\n",
              "      <td>血糖</td>\n",
              "      <td>數字 (float64)</td>\n",
              "      <td>0</td>\n",
              "      <td>1236</td>\n",
              "      <td>mg/dL</td>\n",
              "      <td>連續血糖濃度值（四捨五入至小數第一位）</td>\n",
              "      <td>無</td>\n",
              "      <td>範圍: 39.6 ~ 340.2, 平均: 156.4</td>\n",
              "    </tr>\n",
              "  </tbody>\n",
              "</table>\n",
              "</div>\n",
              "    <div class=\"colab-df-buttons\">\n",
              "\n",
              "  <div class=\"colab-df-container\">\n",
              "    <button class=\"colab-df-convert\" onclick=\"convertToInteractive('df-26577872-1e6c-4e29-a70c-0a31e03d443e')\"\n",
              "            title=\"Convert this dataframe to an interactive table.\"\n",
              "            style=\"display:none;\">\n",
              "\n",
              "  <svg xmlns=\"http://www.w3.org/2000/svg\" height=\"24px\" viewBox=\"0 -960 960 960\">\n",
              "    <path d=\"M120-120v-720h720v720H120Zm60-500h600v-160H180v160Zm220 220h160v-160H400v160Zm0 220h160v-160H400v160ZM180-400h160v-160H180v160Zm440 0h160v-160H620v160ZM180-180h160v-160H180v160Zm440 0h160v-160H620v160Z\"/>\n",
              "  </svg>\n",
              "    </button>\n",
              "\n",
              "  <style>\n",
              "    .colab-df-container {\n",
              "      display:flex;\n",
              "      gap: 12px;\n",
              "    }\n",
              "\n",
              "    .colab-df-convert {\n",
              "      background-color: #E8F0FE;\n",
              "      border: none;\n",
              "      border-radius: 50%;\n",
              "      cursor: pointer;\n",
              "      display: none;\n",
              "      fill: #1967D2;\n",
              "      height: 32px;\n",
              "      padding: 0 0 0 0;\n",
              "      width: 32px;\n",
              "    }\n",
              "\n",
              "    .colab-df-convert:hover {\n",
              "      background-color: #E2EBFA;\n",
              "      box-shadow: 0px 1px 2px rgba(60, 64, 67, 0.3), 0px 1px 3px 1px rgba(60, 64, 67, 0.15);\n",
              "      fill: #174EA6;\n",
              "    }\n",
              "\n",
              "    .colab-df-buttons div {\n",
              "      margin-bottom: 4px;\n",
              "    }\n",
              "\n",
              "    [theme=dark] .colab-df-convert {\n",
              "      background-color: #3B4455;\n",
              "      fill: #D2E3FC;\n",
              "    }\n",
              "\n",
              "    [theme=dark] .colab-df-convert:hover {\n",
              "      background-color: #434B5C;\n",
              "      box-shadow: 0px 1px 3px 1px rgba(0, 0, 0, 0.15);\n",
              "      filter: drop-shadow(0px 1px 2px rgba(0, 0, 0, 0.3));\n",
              "      fill: #FFFFFF;\n",
              "    }\n",
              "  </style>\n",
              "\n",
              "    <script>\n",
              "      const buttonEl =\n",
              "        document.querySelector('#df-26577872-1e6c-4e29-a70c-0a31e03d443e button.colab-df-convert');\n",
              "      buttonEl.style.display =\n",
              "        google.colab.kernel.accessAllowed ? 'block' : 'none';\n",
              "\n",
              "      async function convertToInteractive(key) {\n",
              "        const element = document.querySelector('#df-26577872-1e6c-4e29-a70c-0a31e03d443e');\n",
              "        const dataTable =\n",
              "          await google.colab.kernel.invokeFunction('convertToInteractive',\n",
              "                                                    [key], {});\n",
              "        if (!dataTable) return;\n",
              "\n",
              "        const docLinkHtml = 'Like what you see? Visit the ' +\n",
              "          '<a target=\"_blank\" href=https://colab.research.google.com/notebooks/data_table.ipynb>data table notebook</a>'\n",
              "          + ' to learn more about interactive tables.';\n",
              "        element.innerHTML = '';\n",
              "        dataTable['output_type'] = 'display_data';\n",
              "        await google.colab.output.renderOutput(dataTable, element);\n",
              "        const docLink = document.createElement('div');\n",
              "        docLink.innerHTML = docLinkHtml;\n",
              "        element.appendChild(docLink);\n",
              "      }\n",
              "    </script>\n",
              "  </div>\n",
              "\n",
              "\n",
              "  <div id=\"id_592cc0aa-22de-4fe1-b737-7dfb0a1219e2\">\n",
              "    <style>\n",
              "      .colab-df-generate {\n",
              "        background-color: #E8F0FE;\n",
              "        border: none;\n",
              "        border-radius: 50%;\n",
              "        cursor: pointer;\n",
              "        display: none;\n",
              "        fill: #1967D2;\n",
              "        height: 32px;\n",
              "        padding: 0 0 0 0;\n",
              "        width: 32px;\n",
              "      }\n",
              "\n",
              "      .colab-df-generate:hover {\n",
              "        background-color: #E2EBFA;\n",
              "        box-shadow: 0px 1px 2px rgba(60, 64, 67, 0.3), 0px 1px 3px 1px rgba(60, 64, 67, 0.15);\n",
              "        fill: #174EA6;\n",
              "      }\n",
              "\n",
              "      [theme=dark] .colab-df-generate {\n",
              "        background-color: #3B4455;\n",
              "        fill: #D2E3FC;\n",
              "      }\n",
              "\n",
              "      [theme=dark] .colab-df-generate:hover {\n",
              "        background-color: #434B5C;\n",
              "        box-shadow: 0px 1px 3px 1px rgba(0, 0, 0, 0.15);\n",
              "        filter: drop-shadow(0px 1px 2px rgba(0, 0, 0, 0.3));\n",
              "        fill: #FFFFFF;\n",
              "      }\n",
              "    </style>\n",
              "    <button class=\"colab-df-generate\" onclick=\"generateWithVariable('df_dict_all')\"\n",
              "            title=\"Generate code using this dataframe.\"\n",
              "            style=\"display:none;\">\n",
              "\n",
              "  <svg xmlns=\"http://www.w3.org/2000/svg\" height=\"24px\"viewBox=\"0 0 24 24\"\n",
              "       width=\"24px\">\n",
              "    <path d=\"M7,19H8.4L18.45,9,17,7.55,7,17.6ZM5,21V16.75L18.45,3.32a2,2,0,0,1,2.83,0l1.4,1.43a1.91,1.91,0,0,1,.58,1.4,1.91,1.91,0,0,1-.58,1.4L9.25,21ZM18.45,9,17,7.55Zm-12,3A5.31,5.31,0,0,0,4.9,8.1,5.31,5.31,0,0,0,1,6.5,5.31,5.31,0,0,0,4.9,4.9,5.31,5.31,0,0,0,6.5,1,5.31,5.31,0,0,0,8.1,4.9,5.31,5.31,0,0,0,12,6.5,5.46,5.46,0,0,0,6.5,12Z\"/>\n",
              "  </svg>\n",
              "    </button>\n",
              "    <script>\n",
              "      (() => {\n",
              "      const buttonEl =\n",
              "        document.querySelector('#id_592cc0aa-22de-4fe1-b737-7dfb0a1219e2 button.colab-df-generate');\n",
              "      buttonEl.style.display =\n",
              "        google.colab.kernel.accessAllowed ? 'block' : 'none';\n",
              "\n",
              "      buttonEl.onclick = () => {\n",
              "        google.colab.notebook.generateWithVariable('df_dict_all');\n",
              "      }\n",
              "      })();\n",
              "    </script>\n",
              "  </div>\n",
              "\n",
              "    </div>\n",
              "  </div>\n"
            ],
            "application/vnd.google.colaboratory.intrinsic+json": {
              "type": "dataframe",
              "variable_name": "df_dict_all",
              "summary": "{\n  \"name\": \"df_dict_all\",\n  \"rows\": 7,\n  \"fields\": [\n    {\n      \"column\": \"\\u8cc7\\u6599\\u6a94\\u6848\",\n      \"properties\": {\n        \"dtype\": \"category\",\n        \"num_unique_values\": 3,\n        \"samples\": [\n          \"cgm_dirty.csv (1001\\u865f\\u539f\\u59cb)\",\n          \"cgm_one_patient.csv (1001\\u865f\\u6e05\\u7406\\u5f8c)\",\n          \"cgm_patient_b.csv (1006\\u865f\\u5c0d\\u7167\\u7d44)\"\n        ],\n        \"semantic_type\": \"\",\n        \"description\": \"\"\n      }\n    },\n    {\n      \"column\": \"\\u6b04\\u540d\",\n      \"properties\": {\n        \"dtype\": \"string\",\n        \"num_unique_values\": 5,\n        \"samples\": [\n          \"CGM\",\n          \"\\u8840\\u7cd6\",\n          \"Dietary intake\"\n        ],\n        \"semantic_type\": \"\",\n        \"description\": \"\"\n      }\n    },\n    {\n      \"column\": \"\\u578b\\u614b\",\n      \"properties\": {\n        \"dtype\": \"category\",\n        \"num_unique_values\": 3,\n        \"samples\": [\n          \"\\u65e5\\u671f\\u6642\\u9593 (\\u5b57\\u4e32\\u8f49 datetime64)\",\n          \"\\u6578\\u5b57 (float64)\",\n          \"\\u6587\\u5b57 (object)\"\n        ],\n        \"semantic_type\": \"\",\n        \"description\": \"\"\n      }\n    },\n    {\n      \"column\": \"\\u7f3a\\u503c\\u6578\",\n      \"properties\": {\n        \"dtype\": \"number\",\n        \"std\": 244,\n        \"min\": 0,\n        \"max\": 648,\n        \"num_unique_values\": 2,\n        \"samples\": [\n          648,\n          0\n        ],\n        \"semantic_type\": \"\",\n        \"description\": \"\"\n      }\n    },\n    {\n      \"column\": \"\\u53ef\\u7528\\u5217\\u6578\",\n      \"properties\": {\n        \"dtype\": \"number\",\n        \"std\": 418,\n        \"min\": 10,\n        \"max\": 1236,\n        \"num_unique_values\": 3,\n        \"samples\": [\n          658,\n          10\n        ],\n        \"semantic_type\": \"\",\n        \"description\": \"\"\n      }\n    },\n    {\n      \"column\": \"\\u55ae\\u4f4d\",\n      \"properties\": {\n        \"dtype\": \"string\",\n        \"num_unique_values\": 4,\n        \"samples\": [\n          \"mg/dL\",\n          \"\\u7121\\uff08YYYY-MM-DD HH:MM\\uff09\"\n        ],\n        \"semantic_type\": \"\",\n        \"description\": \"\"\n      }\n    },\n    {\n      \"column\": \"\\u9019\\u4e00\\u6b04\\u662f\\u4ec0\\u9ebc\",\n      \"properties\": {\n        \"dtype\": \"string\",\n        \"num_unique_values\": 5,\n        \"samples\": [\n          \"\\u9023\\u7e8c\\u8840\\u7cd6\\u611f\\u6e2c\\u5668\\u91cf\\u6e2c\\u4e4b\\u8840\\u7cd6\\u6fc3\\u5ea6\\u503c\",\n          \"\\u9023\\u7e8c\\u8840\\u7cd6\\u6fc3\\u5ea6\\u503c\\uff08\\u56db\\u6368\\u4e94\\u5165\\u81f3\\u5c0f\\u6578\\u7b2c\\u4e00\\u4f4d\\uff09\"\n        ],\n        \"semantic_type\": \"\",\n        \"description\": \"\"\n      }\n    },\n    {\n      \"column\": \"\\u7f3a\\u503c\\u539f\\u672c\\u600e\\u9ebc\\u5beb\",\n      \"properties\": {\n        \"dtype\": \"category\",\n        \"num_unique_values\": 2,\n        \"samples\": [\n          \"\\u300c\\u672a\\u8a18\\u9304\\u300d(636\\u7b46)\\u3001\\u300cdata not available\\u300d(12\\u7b46)\",\n          \"\\u7121\"\n        ],\n        \"semantic_type\": \"\",\n        \"description\": \"\"\n      }\n    },\n    {\n      \"column\": \"\\u6578\\u503c\\u5206\\u5e03\\u8207\\u7bc4\\u570d\\u6458\\u8981\",\n      \"properties\": {\n        \"dtype\": \"string\",\n        \"num_unique_values\": 6,\n        \"samples\": [\n          \"\\u8d77\\u8a16: 2021-07-30 16:43:00 ~ 2021-08-06 12:58:00\",\n          \"\\u7bc4\\u570d: 48.6 ~ 307.8, \\u5e73\\u5747: 196.8\"\n        ],\n        \"semantic_type\": \"\",\n        \"description\": \"\"\n      }\n    }\n  ]\n}"
            }
          },
          "metadata": {}
        },
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "\n",
            "=== Cleaning Log 預覽 ===\n"
          ]
        },
        {
          "output_type": "display_data",
          "data": {
            "text/plain": [
              "                  步驟                   處理欄位  \\\n",
              "0     Step 1：文字缺值標準化         Dietary intake   \n",
              "1     Step 2：高缺值欄位處置         Dietary intake   \n",
              "2       Step 3：重複值檢核       全欄位 / date / CGM   \n",
              "3     Step 4：數值合理性檢核                    CGM   \n",
              "4  Step 5：時間轉型與欄名標準化  date -> 時間, CGM -> 血糖   \n",
              "\n",
              "                                                問題描述  \\\n",
              "0  缺值以文字 ['未記錄', 'data not available'] 記錄，isna() ...   \n",
              "1   飲食欄缺值率達 98.5%（648/658），若刪列會使有效樣本剩 10 筆並導致 TIR 失真   \n",
              "2                    血糖數值重複 538 次，但整列重複 0 次、時間重複 0 次   \n",
              "3         檢核數值範圍 [48.6, 307.8] 是否超出感測器合理區間 [40, 400]   \n",
              "4                      原始時間為字串（object），繪圖會導致 X 軸標籤重疊   \n",
              "\n",
              "                                        處理方式  處理前筆數  處理後筆數  \\\n",
              "0                 使用 .replace() 統一轉換為 np.nan    658    658   \n",
              "1        捨棄 Dietary intake 欄位，保留全部 658 列血糖紀錄    658    658   \n",
              "2                保留全部紀錄（不執行 drop_duplicates）    658    658   \n",
              "3                             全數通過合理性檢核，無需剔除    658    658   \n",
              "4  使用 pd.to_datetime() 轉為 datetime64，並統一中文欄名    658    658   \n",
              "\n",
              "                             備註  \n",
              "0        共辨識出 648 筆缺值（可用僅 10 筆）  \n",
              "1               欄位數由 3 欄精簡為 2 欄  \n",
              "2          不同時間測得相同血糖屬正常現象，不可誤刪  \n",
              "3                      異常筆數：0 筆  \n",
              "4  與 cgm_one_patient.csv 格式完全一致  "
            ],
            "text/html": [
              "\n",
              "  <div id=\"df-95184131-bc18-465a-8d3d-12c1d4330e2d\" class=\"colab-df-container\">\n",
              "    <div>\n",
              "<style scoped>\n",
              "    .dataframe tbody tr th:only-of-type {\n",
              "        vertical-align: middle;\n",
              "    }\n",
              "\n",
              "    .dataframe tbody tr th {\n",
              "        vertical-align: top;\n",
              "    }\n",
              "\n",
              "    .dataframe thead th {\n",
              "        text-align: right;\n",
              "    }\n",
              "</style>\n",
              "<table border=\"1\" class=\"dataframe\">\n",
              "  <thead>\n",
              "    <tr style=\"text-align: right;\">\n",
              "      <th></th>\n",
              "      <th>步驟</th>\n",
              "      <th>處理欄位</th>\n",
              "      <th>問題描述</th>\n",
              "      <th>處理方式</th>\n",
              "      <th>處理前筆數</th>\n",
              "      <th>處理後筆數</th>\n",
              "      <th>備註</th>\n",
              "    </tr>\n",
              "  </thead>\n",
              "  <tbody>\n",
              "    <tr>\n",
              "      <th>0</th>\n",
              "      <td>Step 1：文字缺值標準化</td>\n",
              "      <td>Dietary intake</td>\n",
              "      <td>缺值以文字 ['未記錄', 'data not available'] 記錄，isna() ...</td>\n",
              "      <td>使用 .replace() 統一轉換為 np.nan</td>\n",
              "      <td>658</td>\n",
              "      <td>658</td>\n",
              "      <td>共辨識出 648 筆缺值（可用僅 10 筆）</td>\n",
              "    </tr>\n",
              "    <tr>\n",
              "      <th>1</th>\n",
              "      <td>Step 2：高缺值欄位處置</td>\n",
              "      <td>Dietary intake</td>\n",
              "      <td>飲食欄缺值率達 98.5%（648/658），若刪列會使有效樣本剩 10 筆並導致 TIR 失真</td>\n",
              "      <td>捨棄 Dietary intake 欄位，保留全部 658 列血糖紀錄</td>\n",
              "      <td>658</td>\n",
              "      <td>658</td>\n",
              "      <td>欄位數由 3 欄精簡為 2 欄</td>\n",
              "    </tr>\n",
              "    <tr>\n",
              "      <th>2</th>\n",
              "      <td>Step 3：重複值檢核</td>\n",
              "      <td>全欄位 / date / CGM</td>\n",
              "      <td>血糖數值重複 538 次，但整列重複 0 次、時間重複 0 次</td>\n",
              "      <td>保留全部紀錄（不執行 drop_duplicates）</td>\n",
              "      <td>658</td>\n",
              "      <td>658</td>\n",
              "      <td>不同時間測得相同血糖屬正常現象，不可誤刪</td>\n",
              "    </tr>\n",
              "    <tr>\n",
              "      <th>3</th>\n",
              "      <td>Step 4：數值合理性檢核</td>\n",
              "      <td>CGM</td>\n",
              "      <td>檢核數值範圍 [48.6, 307.8] 是否超出感測器合理區間 [40, 400]</td>\n",
              "      <td>全數通過合理性檢核，無需剔除</td>\n",
              "      <td>658</td>\n",
              "      <td>658</td>\n",
              "      <td>異常筆數：0 筆</td>\n",
              "    </tr>\n",
              "    <tr>\n",
              "      <th>4</th>\n",
              "      <td>Step 5：時間轉型與欄名標準化</td>\n",
              "      <td>date -&gt; 時間, CGM -&gt; 血糖</td>\n",
              "      <td>原始時間為字串（object），繪圖會導致 X 軸標籤重疊</td>\n",
              "      <td>使用 pd.to_datetime() 轉為 datetime64，並統一中文欄名</td>\n",
              "      <td>658</td>\n",
              "      <td>658</td>\n",
              "      <td>與 cgm_one_patient.csv 格式完全一致</td>\n",
              "    </tr>\n",
              "  </tbody>\n",
              "</table>\n",
              "</div>\n",
              "    <div class=\"colab-df-buttons\">\n",
              "\n",
              "  <div class=\"colab-df-container\">\n",
              "    <button class=\"colab-df-convert\" onclick=\"convertToInteractive('df-95184131-bc18-465a-8d3d-12c1d4330e2d')\"\n",
              "            title=\"Convert this dataframe to an interactive table.\"\n",
              "            style=\"display:none;\">\n",
              "\n",
              "  <svg xmlns=\"http://www.w3.org/2000/svg\" height=\"24px\" viewBox=\"0 -960 960 960\">\n",
              "    <path d=\"M120-120v-720h720v720H120Zm60-500h600v-160H180v160Zm220 220h160v-160H400v160Zm0 220h160v-160H400v160ZM180-400h160v-160H180v160Zm440 0h160v-160H620v160ZM180-180h160v-160H180v160Zm440 0h160v-160H620v160Z\"/>\n",
              "  </svg>\n",
              "    </button>\n",
              "\n",
              "  <style>\n",
              "    .colab-df-container {\n",
              "      display:flex;\n",
              "      gap: 12px;\n",
              "    }\n",
              "\n",
              "    .colab-df-convert {\n",
              "      background-color: #E8F0FE;\n",
              "      border: none;\n",
              "      border-radius: 50%;\n",
              "      cursor: pointer;\n",
              "      display: none;\n",
              "      fill: #1967D2;\n",
              "      height: 32px;\n",
              "      padding: 0 0 0 0;\n",
              "      width: 32px;\n",
              "    }\n",
              "\n",
              "    .colab-df-convert:hover {\n",
              "      background-color: #E2EBFA;\n",
              "      box-shadow: 0px 1px 2px rgba(60, 64, 67, 0.3), 0px 1px 3px 1px rgba(60, 64, 67, 0.15);\n",
              "      fill: #174EA6;\n",
              "    }\n",
              "\n",
              "    .colab-df-buttons div {\n",
              "      margin-bottom: 4px;\n",
              "    }\n",
              "\n",
              "    [theme=dark] .colab-df-convert {\n",
              "      background-color: #3B4455;\n",
              "      fill: #D2E3FC;\n",
              "    }\n",
              "\n",
              "    [theme=dark] .colab-df-convert:hover {\n",
              "      background-color: #434B5C;\n",
              "      box-shadow: 0px 1px 3px 1px rgba(0, 0, 0, 0.15);\n",
              "      filter: drop-shadow(0px 1px 2px rgba(0, 0, 0, 0.3));\n",
              "      fill: #FFFFFF;\n",
              "    }\n",
              "  </style>\n",
              "\n",
              "    <script>\n",
              "      const buttonEl =\n",
              "        document.querySelector('#df-95184131-bc18-465a-8d3d-12c1d4330e2d button.colab-df-convert');\n",
              "      buttonEl.style.display =\n",
              "        google.colab.kernel.accessAllowed ? 'block' : 'none';\n",
              "\n",
              "      async function convertToInteractive(key) {\n",
              "        const element = document.querySelector('#df-95184131-bc18-465a-8d3d-12c1d4330e2d');\n",
              "        const dataTable =\n",
              "          await google.colab.kernel.invokeFunction('convertToInteractive',\n",
              "                                                    [key], {});\n",
              "        if (!dataTable) return;\n",
              "\n",
              "        const docLinkHtml = 'Like what you see? Visit the ' +\n",
              "          '<a target=\"_blank\" href=https://colab.research.google.com/notebooks/data_table.ipynb>data table notebook</a>'\n",
              "          + ' to learn more about interactive tables.';\n",
              "        element.innerHTML = '';\n",
              "        dataTable['output_type'] = 'display_data';\n",
              "        await google.colab.output.renderOutput(dataTable, element);\n",
              "        const docLink = document.createElement('div');\n",
              "        docLink.innerHTML = docLinkHtml;\n",
              "        element.appendChild(docLink);\n",
              "      }\n",
              "    </script>\n",
              "  </div>\n",
              "\n",
              "\n",
              "  <div id=\"id_c0a0976b-f107-4d74-80cc-a269a082d092\">\n",
              "    <style>\n",
              "      .colab-df-generate {\n",
              "        background-color: #E8F0FE;\n",
              "        border: none;\n",
              "        border-radius: 50%;\n",
              "        cursor: pointer;\n",
              "        display: none;\n",
              "        fill: #1967D2;\n",
              "        height: 32px;\n",
              "        padding: 0 0 0 0;\n",
              "        width: 32px;\n",
              "      }\n",
              "\n",
              "      .colab-df-generate:hover {\n",
              "        background-color: #E2EBFA;\n",
              "        box-shadow: 0px 1px 2px rgba(60, 64, 67, 0.3), 0px 1px 3px 1px rgba(60, 64, 67, 0.15);\n",
              "        fill: #174EA6;\n",
              "      }\n",
              "\n",
              "      [theme=dark] .colab-df-generate {\n",
              "        background-color: #3B4455;\n",
              "        fill: #D2E3FC;\n",
              "      }\n",
              "\n",
              "      [theme=dark] .colab-df-generate:hover {\n",
              "        background-color: #434B5C;\n",
              "        box-shadow: 0px 1px 3px 1px rgba(0, 0, 0, 0.15);\n",
              "        filter: drop-shadow(0px 1px 2px rgba(0, 0, 0, 0.3));\n",
              "        fill: #FFFFFF;\n",
              "      }\n",
              "    </style>\n",
              "    <button class=\"colab-df-generate\" onclick=\"generateWithVariable('df_log')\"\n",
              "            title=\"Generate code using this dataframe.\"\n",
              "            style=\"display:none;\">\n",
              "\n",
              "  <svg xmlns=\"http://www.w3.org/2000/svg\" height=\"24px\"viewBox=\"0 0 24 24\"\n",
              "       width=\"24px\">\n",
              "    <path d=\"M7,19H8.4L18.45,9,17,7.55,7,17.6ZM5,21V16.75L18.45,3.32a2,2,0,0,1,2.83,0l1.4,1.43a1.91,1.91,0,0,1,.58,1.4,1.91,1.91,0,0,1-.58,1.4L9.25,21ZM18.45,9,17,7.55Zm-12,3A5.31,5.31,0,0,0,4.9,8.1,5.31,5.31,0,0,0,1,6.5,5.31,5.31,0,0,0,4.9,4.9,5.31,5.31,0,0,0,6.5,1,5.31,5.31,0,0,0,8.1,4.9,5.31,5.31,0,0,0,12,6.5,5.46,5.46,0,0,0,6.5,12Z\"/>\n",
              "  </svg>\n",
              "    </button>\n",
              "    <script>\n",
              "      (() => {\n",
              "      const buttonEl =\n",
              "        document.querySelector('#id_c0a0976b-f107-4d74-80cc-a269a082d092 button.colab-df-generate');\n",
              "      buttonEl.style.display =\n",
              "        google.colab.kernel.accessAllowed ? 'block' : 'none';\n",
              "\n",
              "      buttonEl.onclick = () => {\n",
              "        google.colab.notebook.generateWithVariable('df_log');\n",
              "      }\n",
              "      })();\n",
              "    </script>\n",
              "  </div>\n",
              "\n",
              "    </div>\n",
              "  </div>\n"
            ],
            "application/vnd.google.colaboratory.intrinsic+json": {
              "type": "dataframe",
              "variable_name": "df_log",
              "summary": "{\n  \"name\": \"df_log\",\n  \"rows\": 5,\n  \"fields\": [\n    {\n      \"column\": \"\\u6b65\\u9a5f\",\n      \"properties\": {\n        \"dtype\": \"string\",\n        \"num_unique_values\": 5,\n        \"samples\": [\n          \"Step 2\\uff1a\\u9ad8\\u7f3a\\u503c\\u6b04\\u4f4d\\u8655\\u7f6e\",\n          \"Step 5\\uff1a\\u6642\\u9593\\u8f49\\u578b\\u8207\\u6b04\\u540d\\u6a19\\u6e96\\u5316\",\n          \"Step 3\\uff1a\\u91cd\\u8907\\u503c\\u6aa2\\u6838\"\n        ],\n        \"semantic_type\": \"\",\n        \"description\": \"\"\n      }\n    },\n    {\n      \"column\": \"\\u8655\\u7406\\u6b04\\u4f4d\",\n      \"properties\": {\n        \"dtype\": \"string\",\n        \"num_unique_values\": 4,\n        \"samples\": [\n          \"\\u5168\\u6b04\\u4f4d / date / CGM\",\n          \"date -> \\u6642\\u9593, CGM -> \\u8840\\u7cd6\",\n          \"Dietary intake\"\n        ],\n        \"semantic_type\": \"\",\n        \"description\": \"\"\n      }\n    },\n    {\n      \"column\": \"\\u554f\\u984c\\u63cf\\u8ff0\",\n      \"properties\": {\n        \"dtype\": \"string\",\n        \"num_unique_values\": 5,\n        \"samples\": [\n          \"\\u98f2\\u98df\\u6b04\\u7f3a\\u503c\\u7387\\u9054 98.5%\\uff08648/658\\uff09\\uff0c\\u82e5\\u522a\\u5217\\u6703\\u4f7f\\u6709\\u6548\\u6a23\\u672c\\u5269 10 \\u7b46\\u4e26\\u5c0e\\u81f4 TIR \\u5931\\u771f\",\n          \"\\u539f\\u59cb\\u6642\\u9593\\u70ba\\u5b57\\u4e32\\uff08object\\uff09\\uff0c\\u7e6a\\u5716\\u6703\\u5c0e\\u81f4 X \\u8ef8\\u6a19\\u7c64\\u91cd\\u758a\",\n          \"\\u8840\\u7cd6\\u6578\\u503c\\u91cd\\u8907 538 \\u6b21\\uff0c\\u4f46\\u6574\\u5217\\u91cd\\u8907 0 \\u6b21\\u3001\\u6642\\u9593\\u91cd\\u8907 0 \\u6b21\"\n        ],\n        \"semantic_type\": \"\",\n        \"description\": \"\"\n      }\n    },\n    {\n      \"column\": \"\\u8655\\u7406\\u65b9\\u5f0f\",\n      \"properties\": {\n        \"dtype\": \"string\",\n        \"num_unique_values\": 5,\n        \"samples\": [\n          \"\\u6368\\u68c4 Dietary intake \\u6b04\\u4f4d\\uff0c\\u4fdd\\u7559\\u5168\\u90e8 658 \\u5217\\u8840\\u7cd6\\u7d00\\u9304\",\n          \"\\u4f7f\\u7528 pd.to_datetime() \\u8f49\\u70ba datetime64\\uff0c\\u4e26\\u7d71\\u4e00\\u4e2d\\u6587\\u6b04\\u540d\",\n          \"\\u4fdd\\u7559\\u5168\\u90e8\\u7d00\\u9304\\uff08\\u4e0d\\u57f7\\u884c drop_duplicates\\uff09\"\n        ],\n        \"semantic_type\": \"\",\n        \"description\": \"\"\n      }\n    },\n    {\n      \"column\": \"\\u8655\\u7406\\u524d\\u7b46\\u6578\",\n      \"properties\": {\n        \"dtype\": \"number\",\n        \"std\": 0,\n        \"min\": 658,\n        \"max\": 658,\n        \"num_unique_values\": 1,\n        \"samples\": [\n          658\n        ],\n        \"semantic_type\": \"\",\n        \"description\": \"\"\n      }\n    },\n    {\n      \"column\": \"\\u8655\\u7406\\u5f8c\\u7b46\\u6578\",\n      \"properties\": {\n        \"dtype\": \"number\",\n        \"std\": 0,\n        \"min\": 658,\n        \"max\": 658,\n        \"num_unique_values\": 1,\n        \"samples\": [\n          658\n        ],\n        \"semantic_type\": \"\",\n        \"description\": \"\"\n      }\n    },\n    {\n      \"column\": \"\\u5099\\u8a3b\",\n      \"properties\": {\n        \"dtype\": \"string\",\n        \"num_unique_values\": 5,\n        \"samples\": [\n          \"\\u6b04\\u4f4d\\u6578\\u7531 3 \\u6b04\\u7cbe\\u7c21\\u70ba 2 \\u6b04\"\n        ],\n        \"semantic_type\": \"\",\n        \"description\": \"\"\n      }\n    }\n  ]\n}"
            }
          },
          "metadata": {}
        }
      ],
      "source": [
        "import pandas as pd\n",
        "import numpy as np\n",
        "\n",
        "# 1. 讀取三份資料\n",
        "df_dirty = pd.read_csv(\"cgm_dirty.csv\")\n",
        "df_p1 = pd.read_csv(\"cgm_one_patient.csv\")\n",
        "df_p2 = pd.read_csv(\"cgm_patient_b.csv\")\n",
        "\n",
        "# 2. 執行資料清理流程（以 cgm_dirty.csv 為例示範完整清理與日誌紀錄）\n",
        "cleaning_logs = []\n",
        "\n",
        "# Step 1: 標記文字缺值為 NaN\n",
        "MISS_STRINGS = [\"未記錄\", \"data not available\"]\n",
        "df_step1 = df_dirty.copy()\n",
        "raw_na = int(df_step1[\"Dietary intake\"].isna().sum())\n",
        "df_step1[\"Dietary intake\"] = df_step1[\"Dietary intake\"].replace(MISS_STRINGS, np.nan)\n",
        "true_na = int(df_step1[\"Dietary intake\"].isna().sum())\n",
        "\n",
        "cleaning_logs.append({\n",
        "    \"步驟\": \"Step 1：文字缺值標準化\",\n",
        "    \"處理欄位\": \"Dietary intake\",\n",
        "    \"問題描述\": f\"缺值以文字 {MISS_STRINGS} 記錄，isna() 原僅抓到 {raw_na} 筆\",\n",
        "    \"處理方式\": \"使用 .replace() 統一轉換為 np.nan\",\n",
        "    \"處理前筆數\": len(df_dirty),\n",
        "    \"處理後筆數\": len(df_step1),\n",
        "    \"備註\": f\"共辨識出 {true_na} 筆缺值（可用僅 {len(df_step1) - true_na} 筆）\"\n",
        "})\n",
        "\n",
        "# Step 2: 處置高缺值欄位（保留所有時間列，移除缺值率 98.5% 的飲食欄）\n",
        "df_step2 = df_step1.drop(columns=[\"Dietary intake\"]).copy()\n",
        "cleaning_logs.append({\n",
        "    \"步驟\": \"Step 2：高缺值欄位處置\",\n",
        "    \"處理欄位\": \"Dietary intake\",\n",
        "    \"問題描述\": \"飲食欄缺值率達 98.5%（648/658），若刪列會使有效樣本剩 10 筆並導致 TIR 失真\",\n",
        "    \"處理方式\": \"捨棄 Dietary intake 欄位，保留全部 658 列血糖紀錄\",\n",
        "    \"處理前筆數\": len(df_step1),\n",
        "    \"處理後筆數\": len(df_step2),\n",
        "    \"備註\": \"欄位數由 3 欄精簡為 2 欄\"\n",
        "})\n",
        "\n",
        "# Step 3: 重複值檢核\n",
        "full_dup = int(df_step2.duplicated().sum())\n",
        "time_dup = int(df_step2[\"date\"].duplicated().sum())\n",
        "val_dup = int(df_step2[\"CGM\"].duplicated().sum())\n",
        "cleaning_logs.append({\n",
        "    \"步驟\": \"Step 3：重複值檢核\",\n",
        "    \"處理欄位\": \"全欄位 / date / CGM\",\n",
        "    \"問題描述\": f\"血糖數值重複 {val_dup} 次，但整列重複 {full_dup} 次、時間重複 {time_dup} 次\",\n",
        "    \"處理方式\": \"保留全部紀錄（不執行 drop_duplicates）\",\n",
        "    \"處理前筆數\": len(df_step2),\n",
        "    \"處理後筆數\": len(df_step2),\n",
        "    \"備註\": \"不同時間測得相同血糖屬正常現象，不可誤刪\"\n",
        "})\n",
        "\n",
        "# Step 4: 不合理值（異常值）範圍檢核\n",
        "LOW, HIGH = 40, 400\n",
        "out_of_range = int(((df_step2[\"CGM\"] < LOW) | (df_step2[\"CGM\"] > HIGH)).sum())\n",
        "cleaning_logs.append({\n",
        "    \"步驟\": \"Step 4：數值合理性檢核\",\n",
        "    \"處理欄位\": \"CGM\",\n",
        "    \"問題描述\": f\"檢核數值範圍 [{df_step2['CGM'].min()}, {df_step2['CGM'].max()}] 是否超出感測器合理區間 [{LOW}, {HIGH}]\",\n",
        "    \"處理方式\": \"全數通過合理性檢核，無需剔除\",\n",
        "    \"處理前筆數\": len(df_step2),\n",
        "    \"處理後筆數\": len(df_step2),\n",
        "    \"備註\": f\"異常筆數：{out_of_range} 筆\"\n",
        "})\n",
        "\n",
        "# Step 5: 時間格式轉換與欄位標準化\n",
        "df_clean = df_step2.rename(columns={\"date\": \"時間\", \"CGM\": \"血糖\"}).copy()\n",
        "df_clean[\"時間_dt\"] = pd.to_datetime(df_clean[\"時間\"])\n",
        "df_clean[\"血糖\"] = df_clean[\"血糖\"].round(1)\n",
        "cleaning_logs.append({\n",
        "    \"步驟\": \"Step 5：時間轉型與欄名標準化\",\n",
        "    \"處理欄位\": \"date -> 時間, CGM -> 血糖\",\n",
        "    \"問題描述\": \"原始時間為字串（object），繪圖會導致 X 軸標籤重疊\",\n",
        "    \"處理方式\": \"使用 pd.to_datetime() 轉為 datetime64，並統一中文欄名\",\n",
        "    \"處理前筆數\": len(df_step2),\n",
        "    \"處理後筆數\": len(df_clean),\n",
        "    \"備註\": \"與 cgm_one_patient.csv 格式完全一致\"\n",
        "})\n",
        "\n",
        "# 匯出 Cleaning Log\n",
        "df_log = pd.DataFrame(cleaning_logs)\n",
        "df_log.to_csv(\"cleaning_log.csv\", index=False, encoding=\"utf-8-sig\")\n",
        "\n",
        "# 3. 自動產生完整資料字典（對齊自提資料檢查.py 格式並擴充統計摘要）\n",
        "def build_data_dictionary(df, file_label, meta_info):\n",
        "    rows = []\n",
        "    n = len(df)\n",
        "    for col in df.columns:\n",
        "        info = meta_info.get(col, {})\n",
        "        # 若為飲食欄，計算包含文字缺值的真實缺值數\n",
        "        if col == \"Dietary intake\":\n",
        "            miss_cnt = int((df[col].isna() | df[col].isin(MISS_STRINGS)).sum())\n",
        "        else:\n",
        "            miss_cnt = int(df[col].isna().sum())\n",
        "        avail_cnt = n - miss_cnt\n",
        "\n",
        "        if pd.api.types.is_numeric_dtype(df[col]):\n",
        "            dtype_str = \"數字 (float64)\"\n",
        "            summary = f\"範圍: {df[col].min()} ~ {df[col].max()}, 平均: {df[col].mean():.1f}\"\n",
        "        elif \"date\" in col or \"時間\" in col:\n",
        "            dtype_str = \"日期時間 (字串轉 datetime64)\"\n",
        "            summary = f\"起訖: {df[col].min()} ~ {df[col].max()}\"\n",
        "        else:\n",
        "            dtype_str = \"文字 (object)\"\n",
        "            summary = f\"不重複有效類別: {df[col].nunique() - 2} 種\"\n",
        "\n",
        "        rows.append({\n",
        "            \"資料檔案\": file_label,\n",
        "            \"欄名\": col,\n",
        "            \"型態\": dtype_str,\n",
        "            \"缺值數\": miss_cnt,\n",
        "            \"可用列數\": avail_cnt,\n",
        "            \"單位\": info.get(\"unit\", \"無\"),\n",
        "            \"這一欄是什麼\": info.get(\"desc\", \"\"),\n",
        "            \"缺值原本怎麼寫\": info.get(\"miss_raw\", \"無\"),\n",
        "            \"數值分布與範圍摘要\": summary\n",
        "        })\n",
        "    return pd.DataFrame(rows)\n",
        "\n",
        "meta = {\n",
        "    \"date\": {\"unit\": \"無（YYYY-MM-DD HH:MM:SS）\", \"desc\": \"第 1001 號病患 CGM 量測時間戳記（每 15 分鐘一筆）\", \"miss_raw\": \"無\"},\n",
        "    \"CGM\": {\"unit\": \"mg/dL\", \"desc\": \"連續血糖感測器量測之血糖濃度值\", \"miss_raw\": \"無\"},\n",
        "    \"Dietary intake\": {\"unit\": \"g（文字含克數）\", \"desc\": \"病患飲食內容與食物重量紀錄\", \"miss_raw\": \"「未記錄」(636筆)、「data not available」(12筆)\"},\n",
        "    \"時間\": {\"unit\": \"無（YYYY-MM-DD HH:MM）\", \"desc\": \"CGM 量測時間戳記（每 15 分鐘一筆）\", \"miss_raw\": \"無\"},\n",
        "    \"血糖\": {\"unit\": \"mg/dL\", \"desc\": \"連續血糖濃度值（四捨五入至小數第一位）\", \"miss_raw\": \"無\"}\n",
        "}\n",
        "\n",
        "df_dict_all = pd.concat([\n",
        "    build_data_dictionary(df_dirty, \"cgm_dirty.csv (1001號原始)\", meta),\n",
        "    build_data_dictionary(df_p1, \"cgm_one_patient.csv (1001號清理後)\", meta),\n",
        "    build_data_dictionary(df_p2, \"cgm_patient_b.csv (1006號對照組)\", meta)\n",
        "], ignore_index=True)\n",
        "\n",
        "df_dict_all.to_csv(\"data_dictionary.csv\", index=False, encoding=\"utf-8-sig\")\n",
        "\n",
        "print(\"=== 資料字典預覽 ===\")\n",
        "display(df_dict_all)\n",
        "print(\"\\n=== Cleaning Log 預覽 ===\")\n",
        "display(df_log)"
      ]
    }
  ]
}
先放一個範例：TIR（目標範圍內的比例）。換成你們題目需要的函式。
"""

# COL = "血糖"

# def tir(frame, low=70, high=180):
#    """回傳血糖在 low–high（含兩端）之間的百分比，取到小數第一位。"""
#    if frame is None or len(frame) == 0:
#        return None

#    g = frame[COL]
#    return round(g.between(low, high).mean() * 100, 1)
    
from pathlib import Path
import numpy as np
import pandas as pd

COL = "血糖"
ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
DAYS = pd.date_range("2021-07-30", "2021-08-06", name="日期")

def load_and_clean(path=None):
    if path is None:
        path = DATA / "cgm_one_patient.csv"
        if not path.exists():
            path = ROOT / "cgm_one_patient.csv"

    raw = pd.read_csv(path, encoding="utf-8-sig")

    d = raw.rename(columns={
        "date": "時間",
        "CGM": COL
    })[["時間", COL]].copy()

    d["時間"] = pd.to_datetime(d["時間"], errors="coerce")
    d[COL] = pd.to_numeric(d[COL], errors="coerce")

    valid = (
        d["時間"].dt.normalize().isin(DAYS)
        & d[COL].between(40, 400)
    )

    d = d.loc[valid].drop_duplicates()
    d = d.sort_values("時間").reset_index(drop=True)

    if d["時間"].duplicated().any():
        raise ValueError("同一時間有不同血糖值，請先核對資料")

    d.attrs["排除筆數"] = len(raw) - len(d)

    return d

def tir(frame, low=70, high=180):
    if frame is None or frame.empty:
        return None

    g = pd.to_numeric(frame[COL], errors="coerce")
    g = g[g.between(40, 400)]

    if g.empty:
        return None

    return round(float(np.mean(
        (g >= low) & (g <= high)
    )) * 100, 1)


def daily_tir_table(frame, low=70, high=180):
    day = pd.to_datetime(
        frame["時間"], errors="coerce"
    ).dt.normalize()

    g = pd.to_numeric(frame[COL], errors="coerce")

    valid = g.between(40, 400) & day.isin(DAYS)
    hits = g[valid].between(low, high)

    t = hits.groupby(day[valid]).agg(["size", "sum"])
    t = t.reindex(DAYS, fill_value=0)

    t.columns = ["有效讀數", "範圍內"]

    n = t["有效讀數"]

    t["TIR(%)"] = (
        100 * t["範圍內"] / n.replace(0, np.nan)
    ).round(1)

    t["涵蓋率(%)"] = (100 * n / 96).round(1)
    t["完整日"] = n == 96

    return t


def draw(df, t, low, high):
    import matplotlib.pyplot as plt
    from matplotlib import font_manager as fm

    font = Path(
        "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
    )

    if not font.exists() and Path("/content").exists():
        import subprocess

        subprocess.run(
            ["apt-get", "-qq", "update"],
            check=True
        )

        subprocess.run(
            ["apt-get", "-qq", "install", "-y", "fonts-noto-cjk"],
            check=True
        )

    if font.exists():
        fm.fontManager.addfont(str(font))
        plt.rcParams["font.family"] = (
            fm.FontProperties(fname=str(font)).get_name()
        )
    else:
        plt.rcParams["font.family"] = [
            "Microsoft JhengHei",
            "PingFang TC",
            "Noto Sans CJK TC"
        ]

    n = t["有效讀數"].sum()
    k = t["範圍內"].sum()

    if n == 0:
        raise ValueError("這 8 天沒有有效資料")

    overall = 100 * k / n

    dates = [
        f"{d.month}/{d.day}" for d in t.index
    ]

    labels = [
        f"{v:.1f}%" if pd.notna(v) else "—"
        for v in t["TIR(%)"]
    ]

    note = (
        f"血糖 {low}–{high} mg/dL（含兩端）計入 TIR。"
        f"有效範圍 40–400 mg/dL，採用 {n} 筆，"
        f"排除 {df.attrs['排除筆數']} 筆。"
    )

    ink = "#272525"
    red = "#8B3040"

    plt.rcParams.update({
        "text.color": ink,
        "font.size": 12,
        "figure.facecolor": "white"
    })

    fig, ax = plt.subplots(figsize=(9, 5.6))

    fig.subplots_adjust(
        left=.055, right=.945,
        top=.86, bottom=.135
    )

    ax.axis("off")
    ax.set_title("8 天量測筆數與TIR表", fontsize=17, pad=16)

    rows = [
        [dates[i], count, hits, labels[i]]
        for i, (count, hits) in enumerate(
            zip(t["有效讀數"], t["範圍內"])
        )
    ]

    rows.append(["全期", n, k, f"{overall:.1f}%"])

    table = ax.table(
        cellText=rows,
        colLabels=[
            "日期（月/日）",
            "量測筆數（筆）",
            "目標範圍內（筆）",
            "TIR（%）"
        ],
        cellLoc="center",
        bbox=[0, 0, 1, 1],
        edges="open"
    )

    table.auto_set_font_size(False)
    table.set_fontsize(13)

    for (r, c), cell in table.get_celld().items():
        if r in (0, len(rows)):
            cell.visible_edges = "TB"
            cell.set_linewidth(.9)
            cell.set_edgecolor("#555555")

        if c == 3 and r > 0:
            cell.get_text().set_color(red)

    fig.text(.055, .045, note, fontsize=10.5)

    fig.savefig(
        DATA / "8天筆數與TIR摘要表.png",
        dpi=240
    )

    plt.show()
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(10, 5.8))

    fig.subplots_adjust(
        left=.105, right=.965,
        top=.85, bottom=.255
    )

    ax.set_title(
        "7/30 至 8/6 每日TIR趨勢折線圖",
        fontsize=17,
        pad=22
    )

    ax.set(
        ylim=(0, 100),
        xlim=(-.4, 7.4),
        yticks=range(0, 101, 20)
    )

    ax.set_xticks(
        range(8),
        [
            f"{d}\nn={count}"
            for d, count in zip(dates, t["有效讀數"])
        ]
    )

    ax.set_xlabel("日期（月/日）", labelpad=8)
    ax.set_ylabel("TIR（%）", labelpad=8)

    ax.spines[["top", "right"]].set_visible(False)

    ax.grid(
        axis="y",
        color="#E5E5E5",
        linewidth=.7
    )

    ax.axhline(
        overall,
        color="#686868",
        ls="--",
        lw=1.2,
        label=f"全期 TIR {overall:.1f}%"
    )

    ax.legend(loc="upper right", frameon=False)

    ax.plot(
        range(8),
        t["TIR(%)"],
        "o-",
        color=red,
        lw=2,
        ms=7,
        clip_on=False
    )

    for i, y in enumerate(t["TIR(%)"]):
        if y < 30 or (abs(y - overall) < 9 and y < overall):
            offset = -19
        else:
            offset = 9

        ax.annotate(
            labels[i],
            (i, y),
            xytext=(0, offset),
            textcoords="offset points",
            ha="center",
            fontsize=11
        )

    if (t["有效讀數"].iloc[[0, -1]] < 96).all():
        note += " 首尾兩日未滿整天。"

    fig.text(.06, .05, note, fontsize=10.5)

    fig.savefig(
        DATA / "每日TIR變化.png",
        dpi=240
    )

    plt.show()
    plt.close(fig)


# =====================================================================
# [報告輔助] 中文字型設定（避免 Colab / 本機繪圖中文變方塊）
# =====================================================================
def _setup_cjk_font():
    from matplotlib import font_manager as fm
    import matplotlib.pyplot as plt

    font = Path("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc")
    if font.exists():
        fm.fontManager.addfont(str(font))
        plt.rcParams["font.family"] = fm.FontProperties(fname=str(font)).get_name()
    else:
        plt.rcParams["font.family"] = [
            "Microsoft JhengHei",
            "PingFang TC",
            "Noto Sans CJK TC",
        ]


# =====================================================================
# [報告圖表 3] 每日 TIR 長條圖（對應報告：每日波動與全期平均對照）
# 產出檔案：data/每日TIR長條圖.png
# 解釋重點：最高日（綠）、最低日（紅）、一般日（灰），疊加全期 TIR 虛線
# =====================================================================
def draw_daily_tir_bar(t, low=70, high=180, save_path=None):
    import matplotlib.pyplot as plt

    _setup_cjk_font()  # [註記] 確保中文圖標正常顯示

    valid_t = t.dropna(subset=["TIR(%)"])  # [註記] 排除缺資料日，避免誤判為 0% 最低日
    if valid_t.empty:
        raise ValueError("沒有可用的每日 TIR 資料可繪製長條圖")

    n_total = t["有效讀數"].sum()
    k_total = t["範圍內"].sum()
    overall = 100 * k_total / n_total  # [註記] 全期 TIR 參考線

    dates = [f"{d.month}/{d.day}" for d in t.index]
    vals = t["TIR(%)"].fillna(0).tolist()
    counts = t["有效讀數"].tolist()

    max_day = valid_t["TIR(%)"].idxmax()  # [註記] 報告用：TIR 最高日
    min_day = valid_t["TIR(%)"].idxmin()  # [註記] 報告用：TIR 最低日

    colors = [
        "#2E6F5E" if d == max_day else "#8B3040" if d == min_day else "#9AA5B1"
        for d in t.index
    ]

    plt.rcParams.update({"text.color": "#272525", "figure.facecolor": "white"})
    fig, ax = plt.subplots(figsize=(10, 5.6))

    x = np.arange(len(dates))
    bars = ax.bar(x, vals, color=colors, width=0.62)

    ax.axhline(overall, color="#4A5568", ls="--", lw=1.4, label=f"全期 TIR {overall:.1f}%")
    ax.set_ylim(0, 105)
    ax.set_xticks(x)
    ax.set_xticklabels([f"{d}\nn={c}" for d, c in zip(dates, counts)])
    ax.set_xlabel("日期（月/日）", labelpad=8)
    ax.set_ylabel("TIR（%）", labelpad=8)
    ax.set_title("每日 TIR 長條圖（標示最高／最低日）", fontsize=16, pad=16)
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="y", color="#E5E5E5", linewidth=0.7)
    ax.legend(loc="upper right", frameon=False)

    for bar, d in zip(bars, t.index):
        v = t.loc[d, "TIR(%)"]
        label = "—" if pd.isna(v) else f"{v:.1f}%"
        y_pos = 0 if pd.isna(v) else v
        ax.annotate(
            label,
            (bar.get_x() + bar.get_width() / 2, y_pos),
            xytext=(0, 6),
            textcoords="offset points",
            ha="center",
            fontsize=10.5,
        )

    note = (
        f"目標範圍 {low}–{high} mg/dL。"
        f"最高：{max_day.month}/{max_day.day}（{t.loc[max_day, 'TIR(%)']:.1f}%）；"
        f"最低：{min_day.month}/{min_day.day}（{t.loc[min_day, 'TIR(%)']:.1f}%）。"
    )
    fig.text(0.06, 0.02, note, fontsize=10)
    fig.subplots_adjust(left=0.1, right=0.96, top=0.88, bottom=0.2)

    if save_path is not None:
        fig.savefig(save_path, dpi=240)
    plt.show()
    plt.close(fig)


# =====================================================================
# [報告圖表 4] TIR 最高與最低日比較圖（對應報告：極端日差距與原因討論）
# 產出檔案：data/TIR最高最低日比較.png
# 解釋重點：對照高低日百分比、分子/分母筆數與百分點差距
# =====================================================================
def draw_min_max_days(t, low=70, high=180, save_path=None):
    import matplotlib.pyplot as plt

    _setup_cjk_font()

    valid_t = t.dropna(subset=["TIR(%)"])
    if valid_t.empty:
        raise ValueError("沒有可用的每日 TIR 資料可比較最高／最低日")

    max_idx = valid_t["TIR(%)"].idxmax()
    min_idx = valid_t["TIR(%)"].idxmin()
    max_row = t.loc[max_idx]
    min_row = t.loc[min_idx]

    labels = [
        f"最低日\n{min_idx.month}/{min_idx.day}\n(n={int(min_row['有效讀數'])})",
        f"最高日\n{max_idx.month}/{max_idx.day}\n(n={int(max_row['有效讀數'])})",
    ]
    values = [float(min_row["TIR(%)"]), float(max_row["TIR(%)"])]
    colors = ["#8B3040", "#2E6F5E"]

    plt.rcParams.update({"text.color": "#272525", "figure.facecolor": "white"})
    fig, ax = plt.subplots(figsize=(6.8, 5.2))

    bars = ax.bar(labels, values, color=colors, width=0.48)
    ax.set_ylim(0, 105)
    ax.set_ylabel("TIR（%）", labelpad=8)
    ax.set_title(f"TIR 最高與最低日比較（{low}–{high} mg/dL）", fontsize=15, pad=16)
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="y", color="#E5E5E5", linewidth=0.7)

    for bar, row in zip(bars, [min_row, max_row]):
        txt = f"{row['TIR(%)']:.1f}%\n({int(row['範圍內'])}/{int(row['有效讀數'])} 筆)"
        ax.annotate(
            txt,
            (bar.get_x() + bar.get_width() / 2, bar.get_height()),
            xytext=(0, 8),
            textcoords="offset points",
            ha="center",
            fontsize=11,
        )

    diff = max_row["TIR(%)"] - min_row["TIR(%)"]  # [註記] 高低日差距（百分點）
    fig.text(0.08, 0.03, f"高低日差距：{diff:.1f} 個百分點", fontsize=10.5)
    fig.subplots_adjust(left=0.14, right=0.94, top=0.86, bottom=0.18)

    if save_path is not None:
        fig.savefig(save_path, dpi=240)
    plt.show()
    plt.close(fig)

    return min_idx, max_idx


def main():
    low, high = 70, 180

    df = load_and_clean()
    t = daily_tir_table(df, low, high)

    if df.empty:
        print("這 8 天沒有有效資料，無法計算 TIR。")
        return

    # 交叉驗證
    assert t["有效讀數"].sum() == len(df)

    assert t["範圍內"].sum() == sum(
        low <= x <= high for x in df[COL]
    )

    DATA.mkdir(exist_ok=True)

    df.to_csv(
        DATA / "cgm_cleaned.csv",
        index=False,
        encoding="utf-8-sig"
    )

    t.to_csv(
        DATA / "daily_tir.csv",
        encoding="utf-8-sig"
    )

    print(t)
    print(f"全期 TIR：{tir(df, low, high):.1f}%")

    draw(df, t, low, high)
    draw_daily_tir_bar(t, low, high, save_path=DATA / "每日TIR長條圖.png")
    min_day, max_day = draw_min_max_days(
        t, low, high, save_path=DATA / "TIR最高最低日比較.png"
    )
    print(f"[報告摘要] 最低日：{min_day:%Y-%m-%d}（{t.loc[min_day, 'TIR(%)']:.1f}%）")
    print(f"[報告摘要] 最高日：{max_day:%Y-%m-%d}（{t.loc[max_day, 'TIR(%)']:.1f}%）")


if __name__ == "__main__":
    main()

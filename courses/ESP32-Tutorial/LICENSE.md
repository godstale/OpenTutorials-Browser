# 라이선스 및 제3자 리소스 고지

이 강좌 번들에서 제작자(Make Code)가 직접 작성한 카드 해설문·목차·wiki.md 등의 오리지널 콘텐츠는 `all-rights-reserved`(모든 권리 보유)를 따릅니다. 다만 이 강좌는 아래와 같이 제3자(원저작자)의 영상과 소스 코드를 인용·각색하여 제작되었으므로, 그 출처와 이용 조건을 별도로 고지합니다.

## 1. 유튜브 영상 (동영상 카드)

- **원저작물 출처**: "Make Code" 유튜브 채널 (https://www.youtube.com/@MakeCode) 이 게시한 ESP32 기초 강좌 영상 4편
  1. ESP32 Tutorial #001 : How to use DHT11 and MQTT on TTGO — https://www.youtube.com/watch?v=Sb9ImOrcOa0
  2. ESP32 Tutorial #002 : How to Hack IR remocon — https://www.youtube.com/watch?v=fUKczvqlMEY
  3. ESP32 Tutorial #003 : Blynk 로 4채널 릴레이 제어하기 — https://www.youtube.com/watch?v=f7n_NQOsMRw
  4. ESP32 Tutorial #004 : ESP32-CAM (OV2640) 카메라 웹서버 예제 — https://www.youtube.com/watch?v=tzFKUb5nvu8
- **적용 라이선스/이용 조건**: 표준 유튜브 이용약관에 따른 콘텐츠로, 별도의 재배포 허가 없이 유튜브 플레이어를 통한 **임베드(embed) 재생만 허용**됩니다. 영상 파일 자체를 추출·재배포하거나 다른 목적으로 재가공하는 것은 허용되지 않습니다.
- **각색/인용 범위**: 이 강좌는 각 영상을 유튜브 임베드 카드로 그대로 연결하며, 영상 자체의 내용을 변형하지 않습니다. 영상과 별도로 제공되는 해설 카드(mdx)는 강좌 제작자가 영상 주제와 GitHub 예제 코드(4번째 영상은 Arduino ESP32 표준 예제)를 바탕으로 새로 작성한 오리지널 문서입니다.
- **주의사항**: 영상 저작권은 전적으로 "Make Code" 채널(원저작자)에 있습니다. 학습자는 임베드된 플레이어를 통한 시청 외의 방식(다운로드, 재편집, 재배포 등)으로 영상을 이용해서는 안 됩니다.

## 2. GitHub 예제 코드 (1~3장)

- **원저작물 출처**: `makepluscode/ttgo-esp32-project` GitHub 저장소 (https://github.com/makepluscode/ttgo-esp32-project), "Make Code" 채널이 영상과 함께 공개한 ESP32 예제 코드 중 `001-dht11-mqtt`, `002-IR-receiver`, `003-Blynk-4ch-Relay-Test` 세 폴더
- **적용 라이선스**: 이 저장소에는 별도의 오픈소스 라이선스 파일(LICENSE)이 첨부되어 있지 않습니다(GitHub 저장소 메타데이터 기준 `license: null`). 즉, 저작권법상 기본값인 "모든 권리를 원저작자가 보유"하는 상태이며, 명시적인 재사용·재배포 허가가 공개되어 있지 않습니다.
- **각색/인용 범위**: 해설 카드에 포함된 예제 코드는 위 저장소의 소스 코드를 학습 목적으로 인용하며, 카드 설명에 맞게 일부 발췌·주석을 보완했습니다.
- **주의사항**: 이 소스 코드를 학습 목적을 넘어 재사용(특히 상업적 이용이나 재배포)하려는 경우, 저장소에 명시적 라이선스가 없으므로 원저작자("Make Code"/`makepluscode`)에게 별도로 이용 허락을 구해야 합니다.

## 3. ESP32-CAM 웹서버 예제 코드 (4장)

- **원저작물 출처**: 4번째 실습(ESP32-CAM 카메라 웹서버)은 `makepluscode/ttgo-esp32-project` 저장소에 해당 소스 코드가 공개되어 있지 않습니다. 해설 카드는 이 실습이 Arduino IDE의 ESP32 보드 패키지(espressif/arduino-esp32 프로젝트)에 기본 포함되어 배포되는 표준 예제 `CameraWebServer`를 사용한다는 사실을 안내하는 내용으로 작성되었습니다.
- **적용 라이선스**: `CameraWebServer` 예제를 포함한 `espressif/arduino-esp32` 프로젝트의 정확한 라이선스 조건은 해당 프로젝트(https://github.com/espressif/arduino-esp32)를 직접 확인해야 합니다. 이 강좌는 해당 예제의 소스 코드를 그대로 수록하지 않으며, 설정 방법과 동작 원리만 설명합니다.
- **주의사항**: 카메라 웹서버 기능을 실제로 사용하려면 학습자가 Arduino IDE에서 직접 해당 예제를 열어 사용해야 하며, 그 코드의 재사용 조건은 이 강좌가 아닌 `espressif/arduino-esp32` 프로젝트의 라이선스를 따릅니다.

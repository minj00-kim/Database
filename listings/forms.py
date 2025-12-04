from django import forms
from .models import Listing, Report, ChatMessage


class ListingForm(forms.ModelForm):
    class Meta:
        model = Listing
        fields = [
            "title",
            "price",
            "category",
            # 등록할 때 status는 숨기고, 뷰에서 기본값 S로 저장
            "location",
            "image1",
            "image2",
            "image3",
            "description",
            "latitude",
            "longitude",
        ]
        widgets = {
            "title": forms.TextInput(
                attrs={
                    "class": "w-full p-3 border border-gray-300 rounded-lg text-sm",
                    "placeholder": "제목을 입력하세요",
                }
            ),
            # 가격: 숫자만 입력하도록 JS로 처리 (input type="text")
            "price": forms.TextInput(
                attrs={
                    "class": "w-full p-3 border border-gray-300 rounded-lg text-sm",
                    "placeholder": "가격(숫자만 입력)",
                    "inputmode": "numeric",
                }
            ),
            "category": forms.Select(
                attrs={
                    "class": "w-full p-3 border border-gray-300 rounded-lg text-sm",
                }
            ),
            "location": forms.TextInput(
                attrs={
                    "id": "id_location",
                    "class": "flex-1 p-3 border border-gray-300 rounded-lg text-sm",
                    "placeholder": "예: 서울 강남구 역삼동 123-4",
                }
            ),
            "image1": forms.ClearableFileInput(
                attrs={"class": "w-full text-sm"}
            ),
            "image2": forms.ClearableFileInput(
                attrs={"class": "w-full text-sm"}
            ),
            "image3": forms.ClearableFileInput(
                attrs={"class": "w-full text-sm"}
            ),
            "description": forms.Textarea(
                attrs={
                    "class": "w-full p-3 border border-gray-300 rounded-lg text-sm",
                    "rows": 6,
                    "placeholder": "상품 상세 설명을 입력하세요.",
                }
            ),

        }

    def clean_price(self):
        """
        가격 입력에서 숫자 외 문자(콤마 등)를 제거하고 정수로 변환.
        """
        value = self.cleaned_data.get("price", "")
        if value is None:
            return 0
        # "1,000" -> "1000"
        digits = "".join(ch for ch in str(value) if ch.isdigit())
        if digits == "":
            raise forms.ValidationError("가격은 숫자만 입력해주세요.")
        return int(digits)


class ChatMessageForm(forms.ModelForm):
    class Meta:
        model = ChatMessage
        fields = ["message"]
        widgets = {
            "message": forms.Textarea(
                attrs={
                    "class": "w-full p-2 border border-gray-300 rounded-lg",
                    "rows": 3,
                    "placeholder": "메시지를 입력하세요...",
                }
            )
        }


class ReportForm(forms.ModelForm):
    class Meta:
        model = Report
        fields = ["report_type", "reason"]
        widgets = {
            "report_type": forms.Select(
                attrs={"class": "w-full p-3 border border-gray-300 rounded-lg"}
            ),
            "reason": forms.Textarea(
                attrs={
                    "class": "w-full p-3 border border-gray-300 rounded-lg",
                    "rows": 5,
                    "placeholder": "신고 사유를 구체적으로 작성해주세요.",
                }
            ),
        }

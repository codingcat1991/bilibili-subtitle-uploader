import unittest
from bsu.bsu import upload_subtitle_by_video, upload_subtitle_by_series
from bsu.parser import BccParser


class TestBsu(unittest.TestCase):

    def setUp(self) -> None:
        self.sessdata = "xxx"
        self.bili_jct = "xxx"
        self.buvid3 = "xxx"

    def test_upload_by_video(self):
        bvid = 'BV1ZAhGzoEAi'  # 修改为自己的bvid
        subtitle_path = '/xxx'  # 修改为自己的字幕路径
        upload_subtitle_by_video(self.sessdata, self.bili_jct, self.buvid3, bvid, subtitle_path)

    def test_upload_by_series(self):
        series_id = 0  # 修改为自己的合集Id
        subtitle_path = '/xxx'  # 修改为自己的字幕路径
        upload_subtitle_by_series(self.sessdata, self.bili_jct, self.buvid3, series_id, subtitle_path)


class TestBccParser(unittest.TestCase):

    def test_ass2bcc(self):
        bcc_dict = BccParser.ass2bcc("/xxx")  # 修改为自己的字幕路径
        assert bcc_dict

    def test_srt2ass(self):
        bcc_dict = BccParser.srt2bcc("/xxx")  # 修改为自己的字幕路径
        assert bcc_dict


if __name__ == '__main__':
    unittest.main()
